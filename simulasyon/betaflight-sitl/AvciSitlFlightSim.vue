<template>
    <UiBox title="Avcı Drone — Betaflight SITL Canlı 3D Uçuş Simülasyonu (6-DOF Fizik & Kumanda)" type="neutral">
        <div class="avci-sitl-root" tabindex="0" ref="rootEl" @keydown="onKeyDown" @keyup="onKeyUp">
            <!-- Üst Durum & Görev Çubuğu -->
            <div class="avci-toolbar">
                <div class="avci-badges">
                    <span class="avci-badge" :class="wsConnected ? 'is-ok' : 'is-err'">
                        {{ wsConnected ? "SITL Fizik Bağlı (500 Hz)" : "SITL Sunucusu Bekleniyor..." }}
                    </span>
                    <span v-if="wsConnected && !telemetry.boot_ready" class="avci-badge is-warn">
                        Kalibrasyon (Bootgrace): {{ telemetry.boot_remaining_s.toFixed(1) }} sn
                    </span>
                    <span v-else class="avci-badge" :class="telemetry.armed ? 'is-armed' : 'is-disarmed'">
                        {{ telemetry.armed ? "ARMED — UÇUŞTA" : "DISARMED — YERDE" }}
                    </span>
                    <span class="avci-badge is-info">Mod: {{ telemetry.mode }} ({{ autopilotLabel }})</span>
                    <span class="avci-badge" :class="gamepadName ? 'is-ok' : 'is-muted'">
                        {{ gamepadName ? `Kumanda: ${gamepadName}` : "USB Kumanda Yok (Klavye / Sanal Kol Aktif)" }}
                    </span>
                </div>

                <div class="avci-actions">
                    <UButton
                        color="success"
                        variant="solid"
                        size="xs"
                        :disabled="!wsConnected"
                        @click="triggerAutopilot('mission1', 10.0)"
                    >
                        Görev 1: 10m Kalkış & İniş
                    </UButton>
                    <UButton
                        color="warning"
                        variant="soft"
                        size="xs"
                        :disabled="!wsConnected"
                        @click="triggerAutopilot('land')"
                    >
                        Yumuşak İniş
                    </UButton>
                    <UButton color="neutral" variant="soft" size="xs" @click="cycleCamera">
                        Kamera: {{ cameraLabel }}
                    </UButton>
                    <UButton color="error" variant="ghost" size="xs" :disabled="!wsConnected" @click="resetFlight">
                        Piste Sıfırla
                    </UButton>
                </div>
            </div>

            <!-- Ana 3D Uçuş Sahnesi + HUD -->
            <div class="avci-arena-grid">
                <div class="avci-viewport" ref="viewportEl">
                    <canvas ref="flightCanvasEl" class="avci-canvas"></canvas>

                    <!-- Sol Üst Canlı Uçuş HUD -->
                    <div class="avci-hud avci-hud--left">
                        <div><strong>İrtifa (Yükseklik):</strong> {{ telemetry.altitude_m.toFixed(2) }} m</div>
                        <div><strong>Yatay Hız:</strong> {{ telemetry.speed_ms.toFixed(2) }} m/s</div>
                        <div><strong>Dikey Hız:</strong> {{ telemetry.vspeed_ms.toFixed(2) }} m/s</div>
                        <div><strong>Yatayda Gidilen Yol:</strong> {{ telemetry.distance_m.toFixed(1) }} m</div>
                        <div>
                            <strong>Konum (D/K):</strong>
                            {{ telemetry.pos_enu[0].toFixed(1) }}m / {{ telemetry.pos_enu[1].toFixed(1) }}m
                        </div>
                        <div>
                            <strong>Roll / Pitch / Yaw:</strong>
                            {{ telemetry.rpy_deg[0].toFixed(1) }}° / {{ telemetry.rpy_deg[1].toFixed(1) }}° /
                            {{ telemetry.rpy_deg[2].toFixed(0) }}°
                        </div>
                    </div>

                    <!-- Sağ Üst Güç & Batarya HUD -->
                    <div class="avci-hud avci-hud--right">
                        <div><strong>Batarya (6S):</strong> {{ telemetry.battery_v.toFixed(2) }} V</div>
                        <div><strong>Akım:</strong> {{ telemetry.current_a.toFixed(1) }} A</div>
                        <div><strong>Tüketim:</strong> {{ telemetry.mah_used }} / 1600 mAh</div>
                        <div><strong>Toplam Kütle:</strong> {{ telemetry.mass_g.toFixed(1) }} g</div>
                        <div><strong>Maks. İtki:</strong> {{ telemetry.max_thrust_total_g }} g</div>
                    </div>

                    <!-- FPV Nişangahı -->
                    <div v-if="cameraMode === 'fpv'" class="avci-fpv-reticle">
                        <div class="avci-crosshair">+</div>
                        <div class="avci-fpv-tag">AVCI FPV KAMERA — 5.8GHz</div>
                    </div>

                    <!-- Ekranda Çift Sanal Kumanda Kolu (Mode 2: Sol=Throttle/Yaw, Sağ=Pitch/Roll) -->
                    <div class="avci-sticks-overlay">
                        <div
                            class="avci-stick-pad"
                            @pointerdown="(e) => startStickDrag('left', e)"
                            title="Sol Kol: Gaz (Dikey) & Yaw (Yatay)"
                        >
                            <div class="avci-stick-label">GAZ / YAW</div>
                            <div
                                class="avci-stick-knob"
                                :style="{
                                    left: `${((rcInput.yaw - 1000) / 1000) * 100}%`,
                                    top: `${(1 - (rcInput.throttle - 1000) / 1000) * 100}%`,
                                }"
                            ></div>
                        </div>

                        <div class="avci-kbd-hint">
                            <span><strong>Space:</strong> ARM</span>
                            <span><strong>W/S:</strong> Gaz</span>
                            <span><strong>A/D:</strong> Yaw</span>
                            <span><strong>Oklar:</strong> Pitch/Roll</span>
                            <span><strong>1/2/3:</strong> Mod</span>
                            <span><strong>C:</strong> Kamera</span>
                        </div>

                        <div
                            class="avci-stick-pad"
                            @pointerdown="(e) => startStickDrag('right', e)"
                            title="Sağ Kol: Pitch (Dikey) & Roll (Yatay)"
                        >
                            <div class="avci-stick-label">PITCH / ROLL</div>
                            <div
                                class="avci-stick-knob"
                                :style="{
                                    left: `${((rcInput.roll - 1000) / 1000) * 100}%`,
                                    top: `${(1 - (rcInput.pitch - 1000) / 1000) * 100}%`,
                                }"
                            ></div>
                        </div>
                    </div>
                </div>

                <!-- Sağ Telemetri & Donanım Ayar Paneli -->
                <div class="avci-side-panel">
                    <div class="avci-card">
                        <div class="avci-card-title">4× AxisFlying AE2306.5 V2 + HQProp 5×5V1S</div>
                        <div v-for="(m, idx) in telemetry.motors" :key="idx" class="avci-motor-row">
                            <div class="avci-motor-hdr">
                                <span>M{{ idx + 1 }} ({{ motorLabels[idx] }})</span>
                                <span>{{ Math.round(m * 100) }}% · {{ telemetry.rpm[idx] }} RPM</span>
                            </div>
                            <div class="avci-bar-bg">
                                <div class="avci-bar-fill" :style="{ width: `${Math.min(100, m * 100)}%` }"></div>
                            </div>
                        </div>
                    </div>

                    <div class="avci-card">
                        <div class="avci-card-title">RC Kanalları (AETR1234 — RadioMaster ELRS)</div>
                        <div class="avci-rc-grid">
                            <div>Roll: <strong>{{ telemetry.rc[0] }}</strong></div>
                            <div>Pitch: <strong>{{ telemetry.rc[1] }}</strong></div>
                            <div>Throttle: <strong>{{ telemetry.rc[2] }}</strong></div>
                            <div>Yaw: <strong>{{ telemetry.rc[3] }}</strong></div>
                            <div>AUX1 (ARM): <strong>{{ telemetry.rc[4] }}</strong></div>
                            <div>AUX2 (Mod): <strong>{{ telemetry.rc[5] }}</strong></div>
                        </div>
                        <div class="mt-2 flex flex-wrap gap-1.5">
                            <UButton
                                size="xs"
                                :color="telemetry.armed ? 'error' : 'success'"
                                variant="soft"
                                @click="toggleManualArm"
                            >
                                {{ telemetry.armed ? "Manuel DISARM" : "Manuel ARM" }}
                            </UButton>
                            <UButton size="xs" color="neutral" variant="soft" @click="setFlightModeAux(1000)">
                                ANGLE
                            </UButton>
                            <UButton size="xs" color="neutral" variant="soft" @click="setFlightModeAux(1500)">
                                HORIZON
                            </UButton>
                            <UButton size="xs" color="neutral" variant="soft" @click="setFlightModeAux(1900)">
                                ACRO
                            </UButton>
                        </div>
                    </div>

                    <div class="avci-card">
                        <div class="avci-card-title">Fizik & 6-STL Kütle Parametreleri</div>
                        <label class="avci-field">
                            <span>Motor Varyantı (Üretici Test Eğrisi)</span>
                            <select v-model="selectedMotor" class="avci-select" @change="pushParams">
                                <option value="1960kv">AE2306.5 V2 — 1960KV (6S, Maks 1760g/motor)</option>
                                <option value="1860kv">AE2306.5 V2 — 1860KV (6S, Maks 1670g/motor)</option>
                            </select>
                        </label>
                        <label class="avci-field mt-2">
                            <span>6-STL Gövde Kütlesi (Geçici Eğitim Varsayımı): {{ airframeMassG }} g</span>
                            <input
                                type="range"
                                min="120"
                                max="650"
                                step="5"
                                v-model.number="airframeMassG"
                                @change="pushParams"
                            />
                        </label>
                        <p class="avci-note">
                            Doğrulanmış donanım (Mamba F722 + 55A ESC 15g, Tattu 6S 240g, 4×Motor 134.8g, GPS 7.5g,
                            Kamera 3.9g, RP1 2.2g, Pervane 16.8g = <strong>420.2 g</strong>) + 6 kapalı STL hacmi
                            (<strong>425.0 cm³</strong>).
                        </p>
                    </div>
                </div>
            </div>
        </div>
    </UiBox>
</template>

<script setup lang="ts">
import { computed, onBeforeUnmount, onMounted, reactive, ref } from "vue";
import * as THREE from "three";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import UiBox from "../elements/UiBox.vue";
import { useFlightControllerStore } from "../../stores/fc";
import { useConnectionStore } from "../../stores/connection";

const DEG2RAD = Math.PI / 180;
const motorLabels = ["Geri CW", "Sağ CCW", "Sol CCW", "İleri CW"];

const fcStore = useFlightControllerStore();
const connectionStore = useConnectionStore();

const rootEl = ref<HTMLElement | null>(null);
const viewportEl = ref<HTMLElement | null>(null);
const flightCanvasEl = ref<HTMLCanvasElement | null>(null);

const wsConnected = ref(false);
const gamepadName = ref("");
const cameraMode = ref<"chase" | "fpv" | "tower">("chase");
const selectedMotor = ref<"1960kv" | "1860kv">("1960kv");
const airframeMassG = ref(226.4);

const telemetry = reactive({
    t: 0,
    boot_ready: false,
    boot_remaining_s: 5.2,
    armed: false,
    mode: "ANGLE",
    autopilot: "manual",
    pos_enu: [0, 0, 0] as [number, number, number],
    vel_enu: [0, 0, 0] as [number, number, number],
    rpy_deg: [0, 0, 0] as [number, number, number],
    altitude_m: 0,
    distance_m: 0,
    mission_phase: "idle",
    speed_ms: 0,
    vspeed_ms: 0,
    motors: [0, 0, 0, 0],
    rpm: [0, 0, 0, 0],
    rc: [1500, 1500, 1000, 1500, 1000, 1000, 1500, 1500],
    battery_v: 25.2,
    current_a: 0.5,
    mah_used: 0,
    mass_g: 646.6,
    max_thrust_total_g: 7040,
});

const rcInput = reactive({
    roll: 1500,
    pitch: 1500,
    throttle: 1000,
    yaw: 1500,
    aux1: 1000,
    aux2: 1000,
});

const autopilotLabel = computed(() => {
    switch (telemetry.autopilot) {
        case "mission1":
            return "Görev 1 (10m)";
        case "mission2":
            return `Görev 2 (${telemetry.mission_phase})`;
        case "hover":
            return "Otonom Hover";
        case "patrol":
            return "Avcı Devriyesi";
        case "land":
            return "Otonom İniş";
        default:
            return "Manuel Kumanda";
    }
});

const cameraLabel = computed(() => {
    if (cameraMode.value === "fpv") return "FPV Avcı";
    if (cameraMode.value === "tower") return "Yer Kulesi";
    return "Takip (Chase)";
});

let ws: WebSocket | null = null;
let reconnectTimer: ReturnType<typeof setTimeout> | null = null;
let animFrameId = 0;

// Three.js nesneleri
let renderer: THREE.WebGLRenderer | null = null;
let scene: THREE.Scene | null = null;
let camera: THREE.PerspectiveCamera | null = null;
let droneRoot: THREE.Group | null = null;
let shadowRing: THREE.Mesh | null = null;
let propMeshes: THREE.Object3D[] = [];
let trailLine: THREE.Line | null = null;
const trailPoints: THREE.Vector3[] = [];
const pressedKeys = new Set<string>();
let activeDragSide: "left" | "right" | null = null;
let activeDragRect: DOMRect | null = null;

function sendWs(payload: Record<string, unknown>) {
    if (ws && ws.readyState === WebSocket.OPEN) {
        ws.send(JSON.stringify(payload));
    }
}

function triggerAutopilot(mode: string, targetAlt?: number) {
    const msg: Record<string, unknown> = { cmd: "autopilot", mode };
    if (targetAlt !== undefined) msg.target_alt = targetAlt;
    sendWs(msg);
}

function resetFlight() {
    rcInput.roll = 1500;
    rcInput.pitch = 1500;
    rcInput.throttle = 1000;
    rcInput.yaw = 1500;
    rcInput.aux1 = 1000;
    trailPoints.length = 0;
    sendWs({ cmd: "reset" });
}

function pushParams() {
    sendWs({
        cmd: "params",
        motor_variant: selectedMotor.value,
        airframe_mass_g: airframeMassG.value,
    });
}

function toggleManualArm() {
    rcInput.aux1 = telemetry.armed ? 1000 : 1850;
    if (!telemetry.armed) {
        rcInput.throttle = 1000;
    }
    sendWs({
        cmd: "rc",
        manual_override: true,
        throttle: rcInput.throttle,
        aux1: rcInput.aux1,
    });
}

function setFlightModeAux(val: number) {
    rcInput.aux2 = val;
    sendWs({ cmd: "rc", aux2: val });
}

function cycleCamera() {
    if (cameraMode.value === "chase") cameraMode.value = "fpv";
    else if (cameraMode.value === "fpv") cameraMode.value = "tower";
    else cameraMode.value = "chase";
}

function connectTelemetryWs() {
    if (ws) {
        try {
            ws.close();
        } catch {
            // ignore
        }
    }
    const url = `ws://${globalThis.location?.hostname || "127.0.0.1"}:5765`;
    ws = new WebSocket(url);
    ws.onopen = () => {
        wsConnected.value = true;
    };
    ws.onmessage = (ev) => {
        try {
            const d = JSON.parse(String(ev.data));
            Object.assign(telemetry, d);
            // Sanal bağlantıda (Virtual Mode) üstteki resmî Betaflight 3D modelini de canlı uçuşla senkronize et
            if (connectionStore.virtualMode && connectionStore.connectedTo === "virtual") {
                fcStore.sensorData.kinematics = [d.rpy_deg[0], d.rpy_deg[1], d.rpy_deg[2]];
            }
            if (d.autopilot !== "manual" && Array.isArray(d.rc)) {
                rcInput.roll = d.rc[0];
                rcInput.pitch = d.rc[1];
                rcInput.throttle = d.rc[2];
                rcInput.yaw = d.rc[3];
                rcInput.aux1 = d.rc[4];
                rcInput.aux2 = d.rc[5];
            }
        } catch {
            // ignore malformed packet
        }
    };
    ws.onclose = () => {
        wsConnected.value = false;
        reconnectTimer = setTimeout(connectTelemetryWs, 1200);
    };
    ws.onerror = () => {
        ws?.close();
    };
}

function buildFlightScene() {
    if (!viewportEl.value || !flightCanvasEl.value) return;
    const width = Math.max(360, viewportEl.value.clientWidth);
    const height = Math.max(340, viewportEl.value.clientHeight);

    scene = new THREE.Scene();
    scene.background = new THREE.Color(0x87ceeb);
    scene.fog = new THREE.FogExp2(0x9bd3eb, 0.0012);

    camera = new THREE.PerspectiveCamera(60, width / height, 0.08, 2500);
    camera.position.set(0, 2.2, 4.5);

    renderer = new THREE.WebGLRenderer({ canvas: flightCanvasEl.value, antialias: true });
    renderer.setPixelRatio(Math.min(globalThis.devicePixelRatio || 1, 2));
    renderer.setSize(width, height);

    const hemi = new THREE.HemisphereLight(0xf0f9ff, 0x2d5a27, 1.25);
    scene.add(hemi);

    const sun = new THREE.DirectionalLight(0xfff7ed, 1.7);
    sun.position.set(35, 65, 25);
    scene.add(sun);

    // Yeşillik Arazi (4000m x 4000m çim zemin) + 800m pist + ağaçlar
    const ground = new THREE.Mesh(
        new THREE.PlaneGeometry(4000, 4000),
        new THREE.MeshStandardMaterial({ color: 0x3a7d34, roughness: 0.94 }),
    );
    ground.rotation.x = -Math.PI / 2;
    scene.add(ground);

    const grid = new THREE.GridHelper(2400, 240, 0x22543d, 0x2f6b2b);
    (grid.material as THREE.Material).transparent = true;
    (grid.material as THREE.Material).opacity = 0.35;
    grid.position.y = 0.01;
    scene.add(grid);

    const runway = new THREE.Mesh(
        new THREE.PlaneGeometry(7, 800),
        new THREE.MeshStandardMaterial({ color: 0x334155, roughness: 0.9 }),
    );
    runway.rotation.x = -Math.PI / 2;
    runway.position.set(0, 0.015, -350);
    scene.add(runway);

    const markerMat = new THREE.MeshBasicMaterial({ color: 0xf8fafc });
    for (let dist = 50; dist <= 700; dist += 50) {
        const bar = new THREE.Mesh(new THREE.PlaneGeometry(5.0, 1.4), markerMat);
        bar.rotation.x = -Math.PI / 2;
        bar.position.set(0, 0.022, -dist);
        scene.add(bar);
    }

    const trunkMat = new THREE.MeshStandardMaterial({ color: 0x5c4033, roughness: 0.9 });
    const leafMat = new THREE.MeshStandardMaterial({ color: 0x1e5631, roughness: 0.85 });
    for (let zPos = 30; zPos >= -720; zPos -= 26) {
        for (const side of [-1, 1]) {
            const xPos = side * (12 + ((Math.abs(zPos) * 7) % 20));
            const tree = new THREE.Group();
            const trunk = new THREE.Mesh(new THREE.CylinderGeometry(0.25, 0.35, 1.8, 6), trunkMat);
            trunk.position.y = 0.9;
            const crown = new THREE.Mesh(new THREE.ConeGeometry(1.9, 4.8, 7), leafMat);
            crown.position.y = 3.8;
            tree.add(trunk, crown);
            tree.position.set(xPos, 0, zPos);
            scene.add(tree);
        }
    }

    // Kalkış Pisti (Helipad)
    const padRing = new THREE.Mesh(
        new THREE.RingGeometry(0.95, 1.12, 48),
        new THREE.MeshBasicMaterial({ color: 0xf59e0b, side: THREE.DoubleSide }),
    );
    padRing.rotation.x = -Math.PI / 2;
    padRing.position.y = 0.02;
    scene.add(padRing);

    // Yere düşen canlı konum/irtifa halkası
    shadowRing = new THREE.Mesh(
        new THREE.RingGeometry(0.22, 0.34, 32),
        new THREE.MeshBasicMaterial({ color: 0x22d3ee, side: THREE.DoubleSide, transparent: true, opacity: 0.75 }),
    );
    shadowRing.rotation.x = -Math.PI / 2;
    shadowRing.position.y = 0.025;
    scene.add(shadowRing);

    // Uçuş izi (trail)
    const trailGeo = new THREE.BufferGeometry();
    trailLine = new THREE.Line(
        trailGeo,
        new THREE.LineBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.75 }),
    );
    scene.add(trailLine);

    // Avcı Drone Kök Grubu + 6 STL'den Üretilmiş quad_x.gltf Modeli + 4 Döner Pervane
    droneRoot = new THREE.Group();
    scene.add(droneRoot);

    // CarbonFrame.stl gerçek Quad+ kol uçları (±119.5 mm: İleri, Geri, Sol, Sağ)
    propMeshes = [];
    const propOffsets: [number, number, number, number][] = [
        [0.0, -0.02, 0.23, 0xef4444],  // M1 Geri (CW)
        [0.23, -0.02, 0.0, 0x22c55e],  // M2 Sağ (CCW)
        [-0.23, -0.02, 0.0, 0x22c55e], // M3 Sol (CCW)
        [0.0, -0.02, -0.23, 0xef4444], // M4 İleri (CW)
    ];
    for (const [px, py, pz, col] of propOffsets) {
        const pGroup = new THREE.Group();
        pGroup.position.set(px, py, pz);
        const blade = new THREE.Mesh(
            new THREE.BoxGeometry(0.22, 0.008, 0.026),
            new THREE.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: 0.25 }),
        );
        const disc = new THREE.Mesh(
            new THREE.CylinderGeometry(0.11, 0.11, 0.004, 24),
            new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0.22 }),
        );
        pGroup.add(blade, disc);
        droneRoot.add(pGroup);
        propMeshes.push(pGroup);
    }

    const loader = new GLTFLoader();
    loader.load(
        "./resources/models/quad_x.gltf",
        (gltf) => {
            const mdl = gltf.scene;
            const box = new THREE.Box3().setFromObject(mdl);
            const size = new THREE.Vector3();
            box.getSize(size);
            const maxDim = Math.max(size.x, size.y, size.z, 0.001);
            const targetSpan = 0.62; // Görsel ölçek (metre)
            const sc = targetSpan / maxDim;
            mdl.scale.setScalar(sc);
            // İnterseptör gövdesini DİK konumlandır: burun (NoseCone) yukarı (+Y), kuyruk (TailCone) tam yere (y=0) değsin
            mdl.rotation.x = -Math.PI / 2;
            mdl.updateMatrixWorld(true);
            const rotBox = new THREE.Box3().setFromObject(mdl);
            const center = new THREE.Vector3();
            rotBox.getCenter(center);
            mdl.position.x -= center.x;
            mdl.position.z -= center.z;
            mdl.position.y -= rotBox.min.y;
            const armHeight = center.y - rotBox.min.y;
            for (const pm of propMeshes) {
                pm.position.y = armHeight;
            }
            droneRoot?.add(mdl);
        },
        undefined,
        () => {
            // Fallback gövde
            const fb = new THREE.Mesh(
                new THREE.BoxGeometry(0.22, 0.07, 0.36),
                new THREE.MeshStandardMaterial({ color: 0x64748b }),
            );
            droneRoot?.add(fb);
        },
    );
}

function pollInputsAndSend() {
    let manualChanged = false;

    // 1. USB Kumanda (RadioMaster Pocket ELRS Gamepad API)
    const pads = navigator.getGamepads ? navigator.getGamepads() : [];
    const activePad = Array.from(pads).find((gp) => gp && gp.connected);
    if (activePad) {
        gamepadName.value = activePad.id.slice(0, 32);
        // Standart OpenTX / EdgeTX USB Joystick eksenleri: axes[0]=Roll, axes[1]=Pitch, axes[2]=Throttle, axes[3]=Yaw
        const ax = activePad.axes;
        if (ax.length >= 4) {
            const newRoll = Math.round(1500 + (ax[0] || 0) * 500);
            const newPitch = Math.round(1500 + (ax[1] || 0) * 500);
            const newThr = Math.round(1500 + (ax[2] || 0) * 500);
            const newYaw = Math.round(1500 + (ax[3] || 0) * 500);
            if (
                Math.abs(newRoll - rcInput.roll) > 8 ||
                Math.abs(newPitch - rcInput.pitch) > 8 ||
                Math.abs(newThr - rcInput.throttle) > 8 ||
                Math.abs(newYaw - rcInput.yaw) > 8
            ) {
                rcInput.roll = newRoll;
                rcInput.pitch = newPitch;
                rcInput.throttle = newThr;
                rcInput.yaw = newYaw;
                manualChanged = true;
            }
        }
        if (activePad.buttons[0]?.pressed && !telemetry.armed) {
            rcInput.aux1 = 1850;
            manualChanged = true;
        } else if (activePad.buttons[1]?.pressed && telemetry.armed) {
            rcInput.aux1 = 1000;
            manualChanged = true;
        }
    } else {
        gamepadName.value = "";
    }

    // 2. Klavye Kontrolleri
    if (pressedKeys.size > 0) {
        if (pressedKeys.has("KeyW")) {
            rcInput.throttle = Math.min(2000, rcInput.throttle + 10);
            manualChanged = true;
        }
        if (pressedKeys.has("KeyS")) {
            rcInput.throttle = Math.max(1000, rcInput.throttle - 10);
            manualChanged = true;
        }
        if (pressedKeys.has("KeyA")) {
            rcInput.yaw = 1340;
            manualChanged = true;
        } else if (pressedKeys.has("KeyD")) {
            rcInput.yaw = 1660;
            manualChanged = true;
        } else if (!activeDragSide && !activePad) {
            if (rcInput.yaw !== 1500) {
                rcInput.yaw = 1500;
                manualChanged = true;
            }
        }

        if (pressedKeys.has("ArrowUp")) {
            rcInput.pitch = 1650;
            manualChanged = true;
        } else if (pressedKeys.has("ArrowDown")) {
            rcInput.pitch = 1350;
            manualChanged = true;
        } else if (!activeDragSide && !activePad && rcInput.pitch !== 1500) {
            rcInput.pitch = 1500;
            manualChanged = true;
        }

        if (pressedKeys.has("ArrowRight")) {
            rcInput.roll = 1650;
            manualChanged = true;
        } else if (pressedKeys.has("ArrowLeft")) {
            rcInput.roll = 1350;
            manualChanged = true;
        } else if (!activeDragSide && !activePad && rcInput.roll !== 1500) {
            rcInput.roll = 1500;
            manualChanged = true;
        }
    } else if (!activeDragSide && !activePad && telemetry.autopilot === "manual") {
        if (rcInput.roll !== 1500 || rcInput.pitch !== 1500 || rcInput.yaw !== 1500) {
            rcInput.roll = 1500;
            rcInput.pitch = 1500;
            rcInput.yaw = 1500;
            manualChanged = true;
        }
    }

    if (manualChanged) {
        sendWs({
            cmd: "rc",
            manual_override: true,
            roll: rcInput.roll,
            pitch: rcInput.pitch,
            throttle: rcInput.throttle,
            yaw: rcInput.yaw,
            aux1: rcInput.aux1,
            aux2: rcInput.aux2,
        });
    }
}

function animateLoop() {
    animFrameId = requestAnimationFrame(animateLoop);
    pollInputsAndSend();

    if (!renderer || !scene || !camera || !droneRoot) return;

    // ENU (East, North, Up) -> Three.js (+X=East, +Y=Up, -Z=North)
    const tx = telemetry.pos_enu[0];
    const ty = Math.max(0.025, telemetry.pos_enu[2] + 0.025);
    const tz = -telemetry.pos_enu[1];

    droneRoot.position.lerp(new THREE.Vector3(tx, ty, tz), 0.38);

    const rollRad = -telemetry.rpy_deg[0] * DEG2RAD;
    const pitchRad = -telemetry.rpy_deg[1] * DEG2RAD;
    const yawRad = -telemetry.rpy_deg[2] * DEG2RAD;
    droneRoot.rotation.set(pitchRad, yawRad, rollRad, "YXZ");

    // Pervane dönüşleri
    for (let i = 0; i < propMeshes.length; i++) {
        const dir = i === 0 || i === 3 ? -1 : 1;
        const spd = telemetry.armed ? 0.25 + telemetry.motors[i] * 1.4 : 0;
        propMeshes[i].rotation.y += dir * spd;
    }

    // Gölge halkası
    if (shadowRing) {
        shadowRing.position.x = droneRoot.position.x;
        shadowRing.position.z = droneRoot.position.z;
        const s = Math.max(0.5, 1.3 - Math.min(0.8, telemetry.altitude_m * 0.05));
        shadowRing.scale.setScalar(s);
    }

    // Uçuş izi güncelle
    if (telemetry.armed && trailLine) {
        const last = trailPoints[trailPoints.length - 1];
        if (!last || last.distanceTo(droneRoot.position) > 0.18) {
            trailPoints.push(droneRoot.position.clone());
            if (trailPoints.length > 350) trailPoints.shift();
            trailLine.geometry.setFromPoints(trailPoints);
        }
    }

    // Kamera modları
    if (cameraMode.value === "chase") {
        const backOffset = new THREE.Vector3(0, 0.15 + 3.2 * Math.tan(Math.PI / 6), 3.2).applyAxisAngle(
            new THREE.Vector3(0, 1, 0),
            yawRad,
        );
        const desiredCam = droneRoot.position.clone().add(backOffset);
        desiredCam.y = Math.max(0.45, desiredCam.y);
        if (new URLSearchParams(globalThis.location.search).get("sunum") === "dikey") {
            camera.position.copy(desiredCam);
        } else {
            camera.position.lerp(desiredCam, 0.14);
        }
        camera.lookAt(droneRoot.position.x, droneRoot.position.y + 0.15, droneRoot.position.z);
    } else if (cameraMode.value === "fpv") {
        const noseOffset = new THREE.Vector3(0, 0.08, -0.22).applyEuler(droneRoot.rotation);
        const lookAhead = new THREE.Vector3(0, -0.05, -12.0).applyEuler(droneRoot.rotation);
        camera.position.copy(droneRoot.position).add(noseOffset);
        camera.lookAt(droneRoot.position.clone().add(lookAhead));
    } else {
        camera.position.lerp(new THREE.Vector3(3.5, 1.7, 4.5), 0.1);
        camera.lookAt(droneRoot.position);
    }

    renderer.render(scene, camera);
}

function onKeyDown(e: KeyboardEvent) {
    if (["Space", "ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"].includes(e.code)) {
        e.preventDefault();
    }
    if (e.code === "Space" && !e.repeat) {
        toggleManualArm();
        return;
    }
    if (e.code === "KeyC" && !e.repeat) {
        cycleCamera();
        return;
    }
    if (e.code === "KeyR" && !e.repeat) {
        resetFlight();
        return;
    }
    if (e.code === "Digit1") setFlightModeAux(1000);
    if (e.code === "Digit2") setFlightModeAux(1500);
    if (e.code === "Digit3") setFlightModeAux(1900);
    pressedKeys.add(e.code);
}

function onKeyUp(e: KeyboardEvent) {
    pressedKeys.delete(e.code);
}

function updateStickFromPointer(e: PointerEvent) {
    if (!activeDragSide || !activeDragRect) return;
    const nx = Math.max(0, Math.min(1, (e.clientX - activeDragRect.left) / activeDragRect.width));
    const ny = Math.max(0, Math.min(1, (e.clientY - activeDragRect.top) / activeDragRect.height));
    if (activeDragSide === "left") {
        rcInput.yaw = Math.round(1000 + nx * 1000);
        rcInput.throttle = Math.round(1000 + (1 - ny) * 1000);
    } else {
        rcInput.roll = Math.round(1000 + nx * 1000);
        rcInput.pitch = Math.round(1000 + (1 - ny) * 1000);
    }
    sendWs({
        cmd: "rc",
        manual_override: true,
        roll: rcInput.roll,
        pitch: rcInput.pitch,
        throttle: rcInput.throttle,
        yaw: rcInput.yaw,
        aux1: rcInput.aux1,
        aux2: rcInput.aux2,
    });
}

function stopStickDrag() {
    if (!activeDragSide) return;
    if (activeDragSide === "left") {
        rcInput.yaw = 1500;
    } else {
        rcInput.roll = 1500;
        rcInput.pitch = 1500;
    }
    activeDragSide = null;
    activeDragRect = null;
    sendWs({
        cmd: "rc",
        manual_override: true,
        roll: rcInput.roll,
        pitch: rcInput.pitch,
        throttle: rcInput.throttle,
        yaw: rcInput.yaw,
        aux1: rcInput.aux1,
        aux2: rcInput.aux2,
    });
}

function startStickDrag(side: "left" | "right", e: PointerEvent) {
    const target = e.currentTarget as HTMLElement;
    activeDragSide = side;
    activeDragRect = target.getBoundingClientRect();
    updateStickFromPointer(e);
}

function onWindowResize() {
    if (!viewportEl.value || !renderer || !camera) return;
    const w = Math.max(360, viewportEl.value.clientWidth);
    const h = Math.max(340, viewportEl.value.clientHeight);
    renderer.setSize(w, h);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
}

onMounted(() => {
    buildFlightScene();
    connectTelemetryWs();
    animFrameId = requestAnimationFrame(animateLoop);
    globalThis.addEventListener("resize", onWindowResize);
    globalThis.addEventListener("pointermove", updateStickFromPointer);
    globalThis.addEventListener("pointerup", stopStickDrag);
});

onBeforeUnmount(() => {
    cancelAnimationFrame(animFrameId);
    if (reconnectTimer) clearTimeout(reconnectTimer);
    ws?.close();
    renderer?.dispose();
    globalThis.removeEventListener("resize", onWindowResize);
    globalThis.removeEventListener("pointermove", updateStickFromPointer);
    globalThis.removeEventListener("pointerup", stopStickDrag);
});
</script>

<style scoped>
.avci-sitl-root {
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
    outline: none;
}
.avci-toolbar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
}
.avci-badges,
.avci-actions {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.4rem;
}
.avci-badge {
    font-size: 0.75rem;
    font-weight: 600;
    padding: 0.2rem 0.55rem;
    border-radius: 999px;
    border: 1px solid rgba(148, 163, 184, 0.3);
}
.avci-badge.is-ok {
    background: rgba(16, 185, 129, 0.16);
    color: #10b981;
    border-color: rgba(16, 185, 129, 0.4);
}
.avci-badge.is-err {
    background: rgba(239, 68, 68, 0.16);
    color: #ef4444;
    border-color: rgba(239, 68, 68, 0.4);
}
.avci-badge.is-warn {
    background: rgba(245, 158, 11, 0.18);
    color: #f59e0b;
    border-color: rgba(245, 158, 11, 0.45);
}
.avci-badge.is-armed {
    background: #dc2626;
    color: #fff;
    border-color: #ef4444;
}
.avci-badge.is-disarmed {
    background: rgba(100, 116, 139, 0.2);
    color: #94a3b8;
}
.avci-badge.is-info {
    background: rgba(56, 189, 248, 0.15);
    color: #38bdf8;
    border-color: rgba(56, 189, 248, 0.35);
}
.avci-badge.is-muted {
    background: rgba(100, 116, 139, 0.12);
    color: #94a3b8;
}
.avci-arena-grid {
    display: grid;
    grid-template-columns: minmax(0, 1fr) 310px;
    gap: 0.75rem;
}
@media (max-width: 1100px) {
    .avci-arena-grid {
        grid-template-columns: 1fr;
    }
}
.avci-viewport {
    position: relative;
    min-height: 430px;
    border-radius: 0.6rem;
    overflow: hidden;
    background: #0b1320;
    border: 1px solid rgba(56, 189, 248, 0.25);
}
.avci-canvas {
    width: 100%;
    height: 100%;
    display: block;
}
.avci-hud {
    position: absolute;
    top: 0.6rem;
    padding: 0.45rem 0.65rem;
    border-radius: 0.45rem;
    background: rgba(15, 23, 42, 0.78);
    backdrop-filter: blur(4px);
    color: #e2e8f0;
    font-size: 0.75rem;
    line-height: 1.38;
    pointer-events: none;
    border: 1px solid rgba(148, 163, 184, 0.2);
}
.avci-hud--left {
    left: 0.6rem;
}
.avci-hud--right {
    right: 0.6rem;
    text-align: right;
}
.avci-fpv-reticle {
    position: absolute;
    inset: 0;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    pointer-events: none;
}
.avci-crosshair {
    color: #22c55e;
    font-size: 2rem;
    font-weight: 300;
    text-shadow: 0 0 8px rgba(34, 197, 94, 0.8);
}
.avci-fpv-tag {
    margin-top: 0.25rem;
    font-size: 0.7rem;
    letter-spacing: 0.08em;
    color: #4ade80;
    background: rgba(0, 0, 0, 0.45);
    padding: 0.1rem 0.45rem;
    border-radius: 4px;
}
.avci-sticks-overlay {
    position: absolute;
    left: 0.75rem;
    right: 0.75rem;
    bottom: 0.65rem;
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    pointer-events: none;
}
.avci-stick-pad {
    position: relative;
    width: 96px;
    height: 96px;
    border-radius: 0.55rem;
    background: rgba(15, 23, 42, 0.68);
    border: 1px solid rgba(148, 163, 184, 0.35);
    pointer-events: auto;
    cursor: grab;
    touch-action: none;
}
.avci-stick-label {
    position: absolute;
    top: 4px;
    left: 0;
    right: 0;
    text-align: center;
    font-size: 0.62rem;
    color: #94a3b8;
    letter-spacing: 0.04em;
}
.avci-stick-knob {
    position: absolute;
    width: 22px;
    height: 22px;
    border-radius: 50%;
    background: #f59e0b;
    border: 2px solid #fff;
    transform: translate(-50%, -50%);
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.5);
}
.avci-kbd-hint {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 0.5rem;
    padding: 0.3rem 0.6rem;
    border-radius: 0.4rem;
    background: rgba(15, 23, 42, 0.72);
    color: #cbd5e1;
    font-size: 0.7rem;
}
.avci-side-panel {
    display: flex;
    flex-direction: column;
    gap: 0.6rem;
}
.avci-card {
    padding: 0.65rem;
    border-radius: 0.5rem;
    border: 1px solid rgba(148, 163, 184, 0.22);
    background: rgba(15, 23, 42, 0.04);
}
.avci-card-title {
    font-size: 0.76rem;
    font-weight: 700;
    margin-bottom: 0.45rem;
}
.avci-motor-row {
    margin-bottom: 0.38rem;
}
.avci-motor-hdr {
    display: flex;
    justify-content: space-between;
    font-size: 0.7rem;
    margin-bottom: 0.15rem;
}
.avci-bar-bg {
    height: 7px;
    border-radius: 999px;
    background: rgba(148, 163, 184, 0.22);
    overflow: hidden;
}
.avci-bar-fill {
    height: 100%;
    background: linear-gradient(90deg, #22c55e, #f59e0b);
    transition: width 60ms linear;
}
.avci-rc-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 0.25rem 0.5rem;
    font-size: 0.73rem;
}
.avci-field {
    display: flex;
    flex-direction: column;
    gap: 0.2rem;
    font-size: 0.72rem;
}
.avci-select {
    padding: 0.25rem 0.4rem;
    border-radius: 0.35rem;
    border: 1px solid rgba(148, 163, 184, 0.35);
    background: transparent;
    font-size: 0.72rem;
}
.avci-note {
    margin-top: 0.4rem;
    font-size: 0.68rem;
    line-height: 1.35;
    opacity: 0.8;
}
</style>
