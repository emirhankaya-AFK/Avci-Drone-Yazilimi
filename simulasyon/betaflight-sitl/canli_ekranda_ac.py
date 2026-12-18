#!/usr/bin/env python3
"""Kullanıcının masaüstünde Betaflight App penceresini açar ve gerçek Betaflight SITL'e bağlar."""

from __future__ import annotations

import subprocess
import time
import urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright


def main() -> None:
    profile_dir = Path("/home/em-rhan/Documents/Codex/2026-12-18/new-chat/work/betaflight-sitl-canli-profil")
    profile_dir.mkdir(parents=True, exist_ok=True)
    log_path = Path("/tmp/avci_betaflight_chrome.log")

    with log_path.open("w") as lf:
        subprocess.Popen(
            [
                "/usr/bin/google-chrome",
                f"--user-data-dir={profile_dir}",
                "--remote-debugging-port=9336",
                "--window-size=1520,1040",
                "--app=http://127.0.0.1:8090",
            ],
            stdout=lf,
            stderr=lf,
            start_new_session=True,
        )

    for _ in range(50):
        try:
            with urllib.request.urlopen("http://127.0.0.1:9336/json/version", timeout=1) as r:
                if r.status == 200:
                    break
        except Exception:
            time.sleep(0.2)

    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp("http://127.0.0.1:9336")
        page = next(pg for ctx in browser.contexts for pg in ctx.pages if pg.url.startswith("http://127.0.0.1:8090"))
        page.evaluate("localStorage.setItem('darkTheme', JSON.stringify({darkTheme: 0}))")
        page.reload(wait_until="domcontentloaded")
        page.wait_for_timeout(2000)
        ok_btn = page.get_by_role("button", name="OK", exact=True)
        if ok_btn.count() > 0 and ok_btn.first.is_visible():
            ok_btn.first.click()

        if page.get_by_role("button", name="Setup", exact=True).count() == 0 or "Disconnect" not in page.locator(".sidebar-connect").inner_text():
            if page.get_by_role("dialog").count() == 0:
                page.get_by_role("button", name="Settings", exact=True).first.click()
                page.get_by_role("menuitem", name="Options", exact=True).click()
            dlg = page.get_by_role("dialog")
            sw0 = dlg.get_by_role("switch").first
            if sw0.get_attribute("aria-checked") != "true":
                sw0.click()
            for lbl in ("Enable manual connection mode", "Enable virtual connection mode"):
                t = page.get_by_text(lbl, exact=True)
                if t.count() > 0:
                    sw = t.locator("../..").get_by_role("switch")
                    if sw.count() > 0 and sw.get_attribute("aria-checked") != "true":
                        sw.click()
            dlg.get_by_role("button", name="Close", exact=True).click()
            page.wait_for_timeout(400)

            page.locator('button[aria-label="Connect"][aria-haspopup="menu"]').click()
            page.wait_for_timeout(300)
            page.get_by_role("menuitem", name="Betaflight SITL", exact=True).click()
            page.locator(".avci-sitl-root").wait_for(timeout=20000)
            page.wait_for_timeout(1200)

        print("Betaflight SITL koyu temada açıldı. Uçuş komutu gönderilmedi.", flush=True)


if __name__ == "__main__":
    main()
