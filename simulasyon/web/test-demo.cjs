"use strict";
// Tests only the standalone educational presentation, not a vehicle or hardware.
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const html = fs.readFileSync(path.join(__dirname, "index.html"), "utf8");
const matches = [...html.matchAll(/<script>\s*([\s\S]*?)<\/script>/g)];

class Element {
  constructor() {
    this.children = []; this.events = {}; this.dataset = {};
    this.style = {}; this.attrs = {}; this.textContent = "";
    this.disabled = false;
  }
  append(...children) { this.children.push(...children); }
  replaceChildren(...children) { this.children = children; }
  addEventListener(name, handler) { this.events[name] = handler; }
  setAttribute(name, value) { this.attrs[name] = value; }
  removeAttribute(name) { delete this.attrs[name]; }
  closest() { return null; }
  click() { if (!this.disabled) this.events.click?.(); }
}

function fixture() {
  assert.equal(matches.length, 1);
  const elements = Object.fromEntries([...html.matchAll(/\bid="([^"]+)"/g)]
    .map(match => [match[1], new Element()]));
  const document = new Element();
  document.getElementById = id => elements[id];
  document.createElement = () => new Element();
  const window = new Element(), timers = new Map();
  let sequence = 0;
  vm.runInNewContext(matches[0][1], {
    document, window,
    setTimeout(handler) { const id = ++sequence; timers.set(id, handler); return id; },
    clearTimeout(id) { timers.delete(id); }
  }, { timeout: 1000, filename: "index.html:inline-script" });
  const tick = () => {
    const next = timers.entries().next();
    assert.equal(next.done, false, "expected a pending timer");
    const [id, handler] = next.value; timers.delete(id); handler();
  };
  const key = (value, extra = {}) => {
    let prevented = false;
    document.events.keydown({
      target: new Element(), key: value, preventDefault() { prevented = true; }, ...extra
    });
    return prevented;
  };
  return { e: elements, timers, tick, key, window };
}

test("standalone document has no external script or stylesheet", () => {
  assert.equal(matches.length, 1);
  assert.equal(/<script[^>]+\bsrc\s*=|<link[^>]+\bhref\s*=/i.test(html), false);
});
test("initial presentation renders and passes all embedded checks", () => {
  const { e, timers } = fixture();
  assert.equal(e.status.textContent, "Hazır");
  assert.equal(e.counter.textContent, "Sahne 1 / 6");
  assert.equal(e.summary.textContent, "14/14 test başarılı");
  assert.equal(e.results.children.length, 14);
  assert.equal(e.results.children.every(row => row.children[1].textContent === "GEÇTİ"), true);
  assert.equal(timers.size, 0);
});
test("all six scene buttons appear and active state is accessible", () => {
  const { e } = fixture();
  assert.equal(e.scenes.children.length, 6);
  assert.equal(e.scenes.children[0].attrs["aria-current"], "step");
  e.scenes.children[2].click();
  assert.equal(e.scenes.children[0].attrs["aria-current"], undefined);
  assert.equal(e.scenes.children[2].attrs["aria-current"], "step");
});
test("play starts exactly one timer", () => {
  const { e, timers } = fixture();
  e.play.click(); e.play.click();
  assert.equal(timers.size, 1);
  assert.equal(e.status.textContent, "Oynatılıyor");
  assert.equal(e.play.disabled, true);
});
test("a timer advances the presentation by a single scene", () => {
  const { e, timers, tick } = fixture();
  e.play.click(); tick();
  assert.equal(e.counter.textContent, "Sahne 2 / 6");
  assert.equal(e.model.dataset.pose, "vertical");
  assert.equal(timers.size, 1);
});
test("manual scene selection cancels an old callback", () => {
  const { e, timers } = fixture();
  e.play.click();
  const stale = timers.values().next().value;
  e.scenes.children[3].click(); stale();
  assert.equal(e.status.textContent, "Sahne inceleme");
  assert.equal(e.counter.textContent, "Sahne 4 / 6");
  assert.equal(timers.size, 0);
});
test("pause clears timers and preserves the scene", () => {
  const { e, timers, tick } = fixture();
  e.play.click(); tick(); e.pause.click();
  assert.equal(e.status.textContent, "Duraklatıldı");
  assert.equal(e.counter.textContent, "Sahne 2 / 6");
  assert.equal(timers.size, 0);
});
test("reset clears scene and event history; stale callback is ignored", () => {
  const { e, timers } = fixture();
  e.play.click();
  const stale = timers.values().next().value;
  e.reset.click(); stale();
  assert.equal(e.counter.textContent, "Sahne 1 / 6");
  assert.equal(e.model.dataset.pose, "neutral");
  assert.equal(e.logs.children.length, 1);
  assert.equal(timers.size, 0);
});
test("completion stops timers; replay returns to start", () => {
  const { e, timers, tick } = fixture();
  e.play.click();
  for (let i = 0; i < 5; i++) tick();
  assert.equal(e.status.textContent, "Tamamlandı");
  assert.equal(e.counter.textContent, "Sahne 6 / 6");
  assert.equal(timers.size, 0);
  e.play.click();
  assert.equal(e.counter.textContent, "Sahne 1 / 6");
  assert.equal(timers.size, 1);
});
test("navigation keys work and respect focused controls", () => {
  const { e, key } = fixture();
  assert.equal(key("ArrowRight"), true);
  assert.equal(e.counter.textContent, "Sahne 2 / 6");
  assert.equal(key("ArrowLeft", { target: { closest: () => true } }), false);
  assert.equal(e.counter.textContent, "Sahne 2 / 6");
  assert.equal(key(" "), true);
  assert.equal(e.status.textContent, "Oynatılıyor");
});
test("scene navigation never exceeds the valid bounds", () => {
  const { e } = fixture();
  e.prev.click();
  assert.equal(e.counter.textContent, "Sahne 1 / 6");
  e.scenes.children[5].click(); e.next.click();
  assert.equal(e.counter.textContent, "Sahne 6 / 6");
  assert.equal(e.next.disabled, true);
});
test("event history remains bounded", () => {
  const { e } = fixture();
  for (let i = 0; i < 70; i++) e.scenes.children[i % 6].click();
  assert.equal(e.logs.children.length, 30);
});
test("pagehide clears pending playback", () => {
  const { e, timers, window } = fixture();
  e.play.click(); window.events.pagehide();
  assert.equal(timers.size, 0);
  assert.equal(e.status.textContent, "Duraklatıldı");
});
