#!/usr/bin/env python3
"""
Avcı Drone — Gerçek Betaflight SITL 6-DOF Fizik Motoru, MSP WebSocket Köprüsü ve Kumanda Sunucusu.

Mimari:
  1. betaflight_SITL.elf (resmî Betaflight C firmware):
     - UDP 9003 (In)  <- 500 Hz 6-DOF fizik motoru (fdm_packet: IMU gyro, acc, quat, GPS, baro)
     - UDP 9004 (In)  <- 50 Hz RC kumanda girişi (rc_packet: AETR1234 — Roll, Pitch, Throttle, Yaw, AUX1 ARM, AUX2 Mode)
     - UDP 9002 (Out) -> 4 motor gerçek PID/mikser PWM çıkışı (servo_packet: M1..M4 [0.0..1.0])
     - TCP 5761       <-> UART1 MSP (MultiWii Serial Protocol)
  2. Port 5760 (WS Binary) <-> TCP 127.0.0.1:5761 MSP Köprüsü:
     - Betaflight App (WebSocket.ts) doğrudan ws://127.0.0.1:5760 adresine bağlanarak gerçek SITL kartını yönetir.
  3. Port 5765 (WS JSON):
     - Betaflight App içindeki 3D Uçuş Alanına 60 Hz canlı telemetri gönderir ve USB kumanda / klavye / sanal stick / otopilot komutlarını alır.
  4. Port 8090 (HTTP):
     - Yerel derlenmiş Betaflight App (Avcı Drone 6-STL glTF modeli + Canlı 3D SITL Uçuş Sahnesi) arayüzünü sunar.
"""

from __future__ import annotations

import argparse
import asyncio
import base64
import hashlib
import json
import math
import os
import shutil
import signal
import socket
import struct
import subprocess
import sys
import tempfile
import threading
import time
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

G = 9.80665
RAD2DEG = 180.0 / math.pi
DEG2RAD = math.pi / 180.0

# 6 STL parçasının kapalı hacim hesabından (cm3) ve Excel donanım listesinden türetilen fizik profilleri
MOTOR_PROFILES: dict[str, dict[str, float]] = {
    "1960kv": {
        "kv": 1960.0,
        "max_thrust_g": 1760.0,  # AxisFlying AE2306.5 V2 1960KV @ 6S 51466/5x5 prop test tablosu
        "max_rpm": 32652.0,
        "max_current_a": 44.54,
        "motor_mass_g": 33.7,
    },
    "1860kv": {
        "kv": 1860.0,
        "max_thrust_g": 1670.0,  # AxisFlying AE2306.5 V2 1860KV @ 6S 51466/5x5 prop test tablosu
        "max_rpm": 31222.0,
        "max_current_a": 36.86,
        "motor_mass_g": 33.45,
    },
}

STL_VOLUMES_CM3: dict[str, float] = {
    "CarbonFrame.stl": 31.90,
    "FrontBody.stl": 67.05,
    "Hatch.stl": 7.67,
    "MidBody.stl": 282.66,
    "NoseCone.stl": 24.51,
    "TailCone.stl": 11.24,
}


def quat_mul(a: tuple[float, float, float, float], b: tuple[float, float, float, float]) -> tuple[float, float, float, float]:
    aw, ax, ay, az = a
    bw, bx, by, bz = b
    return (
        aw * bw - ax * bx - ay * by - az * bz,
        aw * bx + ax * bw + ay * bz - az * by,
        aw * by - ax * bz + ay * bw + az * bx,
        aw * bz + ax * by - ay * bx + az * bw,
    )


def quat_norm(q: tuple[float, float, float, float]) -> tuple[float, float, float, float]:
    n = math.sqrt(q[0] * q[0] + q[1] * q[1] + q[2] * q[2] + q[3] * q[3])
    if n < 1e-12:
        return (1.0, 0.0, 0.0, 0.0)
    return (q[0] / n, q[1] / n, q[2] / n, q[3] / n)


def quat_to_rotmat(q: tuple[float, float, float, float]) -> tuple[tuple[float, float, float], tuple[float, float, float], tuple[float, float, float]]:
    w, x, y, z = q
    return (
        (1.0 - 2.0 * (y * y + z * z), 2.0 * (x * y - w * z), 2.0 * (x * z + w * y)),
        (2.0 * (x * y + w * z), 1.0 - 2.0 * (x * x + z * z), 2.0 * (y * z - w * x)),
        (2.0 * (x * z - w * y), 2.0 * (y * z + w * x), 1.0 - 2.0 * (x * x + y * y)),
    )


def quat_flu_enu_to_bf_rpy_deg(q_flu_enu: tuple[float, float, float, float]) -> tuple[float, float, float]:
    """
    FLU->ENU quaternion M'den Betaflight NWU Euler açılarını (roll: sağ aşağı +, pitch: burun aşağı +, yaw: K=0, D=90) hesaplar.
    """
    # Rz(-pi/2) * M -> FLU->NWU
    k = math.sqrt(0.5)
    mw, mx, my, mz = q_flu_enu
    w = k * (mw + mz)
    x = k * (mx + my)
    y = k * (my - mx)
    z = k * (mz - mw)

    sinr_cosp = 2.0 * (w * x + y * z)
    cosr_cosp = 1.0 - 2.0 * (x * x + y * y)
    roll = math.atan2(sinr_cosp, cosr_cosp) * RAD2DEG

    sinp = 2.0 * (w * y - z * x)
    sinp = max(-1.0, min(1.0, sinp))
    pitch = math.asin(sinp) * RAD2DEG

    siny_cosp = 2.0 * (w * z + x * y)
    cosy_cosp = 1.0 - 2.0 * (y * y + z * z)
    yaw_ccw = math.atan2(siny_cosp, cosy_cosp) * RAD2DEG
    heading = (-yaw_ccw) % 360.0
    return (roll, pitch, heading)


class AvciDronePhysicsEngine:
    """500 Hz 6-DOF katı cisim fizik motoru ve Betaflight SITL UDP köprüsü."""

    def __init__(self, sitl_binary: Path, workdir: Path, motor_variant: str = "1960kv") -> None:
        self.sitl_binary = sitl_binary
        self.workdir = workdir
        self.workdir.mkdir(parents=True, exist_ok=True)

        self.motor_variant = motor_variant if motor_variant in MOTOR_PROFILES else "1960kv"
        self.airframe_mass_g = 226.4  # Geçici eğitim varsayımı: CFRP şasi + %35 PETG/PLA 3D baskı gövde
        self.fixed_electronics_g = 15.0 + 3.9 + 7.5 + 2.2 + 240.0 + (4.0 * 4.2)  # FC/ESC + Cam + GPS + ELRS + 6S LiPo + 4x 5x5 prop = 285.4g

        # Kol geometrisi (CarbonFrame.stl Y=[-119.5, 114.5]mm -> yarı açıklık ~0.088m X ve Y)
        self.arm_x = 0.088
        self.arm_y = 0.088
        self.ixx = 0.0029
        self.iyy = 0.0035
        self.izz = 0.0054
        self.yaw_torque_coeff = 0.016  # N*m / N itki oranı (5x5 pervane)
        self.linear_drag = 0.22
        self.angular_drag = 0.0012

        self.lock = threading.Lock()
        self.running = False
        self.sitl_proc: subprocess.Popen[bytes] | None = None
        self.sitl_log_file: Any = None
        self.boot_monotonic = 0.0

        # Durum değişkenleri (ENU: x=Doğu, y=Kuzey, z=İrtifa)
        self.t_sim = 0.0
        self.pos = [0.0, 0.0, 0.0]
        self.vel = [0.0, 0.0, 0.0]
        self.omega_flu = [0.0, 0.0, 0.0]  # rad/s (wx: sağa yatış, wy: burun aşağı, wz: CCW sola dönüş)
        k = math.sqrt(0.5)
        self.quat: tuple[float, float, float, float] = (k, 0.0, 0.0, k)  # Kuzey'e (+Y_ENU) bakan düz duruş

        self.motors_cmd = [0.0, 0.0, 0.0, 0.0]
        self.motors_actual = [0.0, 0.0, 0.0, 0.0]
        # RC AETR1234: [Roll, Pitch, Throttle, Yaw, AUX1(ARM), AUX2(MODE), AUX3, AUX4...]
        self.rc_channels = [1500, 1500, 1000, 1500, 1000, 1000, 1500, 1500] + [1500] * 8
        self.autopilot_mode: str = "manual"  # manual | hover | patrol | land | mission1 | mission2
        self.mission_phase: str = "idle"
        self.mission_timer: float = 0.0
        self.horiz_distance_m: float = 0.0
        self.arm_zero_throttle_until = 0.0
        self.target_alt = 5.0
        self.patrol_phase = 0.0
        self.battery_mah_used = 0.0
        self.origin_lat = 40.7420  # Sakarya / SUBÜ kampüs referans koordinatı
        self.origin_lon = 30.3320

    @property
    def profile(self) -> dict[str, float]:
        return MOTOR_PROFILES[self.motor_variant]

    @property
    def mass_kg(self) -> float:
        total_g = self.airframe_mass_g + self.fixed_electronics_g + 4.0 * self.profile["motor_mass_g"]
        return max(0.25, total_g / 1000.0)

    def prepare_eeprom(self) -> None:
        eeprom_path = self.workdir / "eeprom.bin"
        cfg_path = self.workdir / "avci_sitl.cfg"
        cfg_lines = [
            "feature RX_UDP",
            "feature GPS",
            "feature TELEMETRY",
            "map AETR1234",
            "aux 0 0 0 1700 2100 0 0",   # ARM: AUX1 >= 1700
            "aux 1 1 1 900 1350 0 0",    # ANGLE: AUX2 ~ 1000
            "aux 2 2 1 1350 1750 0 0",   # HORIZON: AUX2 ~ 1500
            "set small_angle = 180",
            "set runaway_takeoff_prevention = OFF",
            "set gps_rescue_min_sats = 0",
            "set craft_name = AVCI_DRONE",
            "save",
            "",
        ]
        cfg_path.write_text("\n".join(cfg_lines), encoding="utf-8")
        if eeprom_path.exists():
            eeprom_path.unlink()
        subprocess.run(
            [str(self.sitl_binary), "--config", str(cfg_path)],
            cwd=str(self.workdir),
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=15,
        )

    def start(self) -> None:
        self.prepare_eeprom()
        self.sitl_log_file = open(self.workdir / "sitl_runtime.log", "wb")
        self.sitl_proc = subprocess.Popen(
            [str(self.sitl_binary), "--ip", "127.0.0.1"],
            cwd=str(self.workdir),
            stdout=self.sitl_log_file,
            stderr=subprocess.STDOUT,
        )
        self.boot_monotonic = time.monotonic()
        self.running = True
        threading.Thread(target=self._physics_loop, daemon=True).start()

    def stop(self) -> None:
        self.running = False
        if self.sitl_proc and self.sitl_proc.poll() is None:
            self.sitl_proc.terminate()
            try:
                self.sitl_proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                self.sitl_proc.kill()
        if self.sitl_log_file:
            try:
                self.sitl_log_file.close()
            except Exception:
                pass
            self.sitl_log_file = None

    def reset_pose(self) -> None:
        with self.lock:
            self.pos = [0.0, 0.0, 0.0]
            self.vel = [0.0, 0.0, 0.0]
            self.omega_flu = [0.0, 0.0, 0.0]
            k = math.sqrt(0.5)
            self.quat = (k, 0.0, 0.0, k)
            self.motors_cmd = [0.0, 0.0, 0.0, 0.0]
            self.motors_actual = [0.0, 0.0, 0.0, 0.0]
            self.autopilot_mode = "manual"
            self.mission_phase = "idle"
            self.mission_timer = 0.0
            self.horiz_distance_m = 0.0
            self.rc_channels[0] = 1500
            self.rc_channels[1] = 1500
            self.rc_channels[2] = 1000
            self.rc_channels[3] = 1500
            self.rc_channels[4] = 1000  # DISARM

    def set_rc(self, channels: dict[str, Any]) -> None:
        with self.lock:
            if channels.get("manual_override", False) and self.autopilot_mode != "manual":
                self.autopilot_mode = "manual"
            prev_aux1 = self.rc_channels[4]
            mapping = {"roll": 0, "pitch": 1, "throttle": 2, "yaw": 3, "aux1": 4, "aux2": 5}
            for key, idx in mapping.items():
                if key in channels:
                    val = int(max(1000, min(2000, round(float(channels[key])))))
                    self.rc_channels[idx] = val
            boot_elapsed = time.monotonic() - self.boot_monotonic if self.boot_monotonic else 0.0
            if prev_aux1 < 1700 and self.rc_channels[4] >= 1700:
                self.arm_zero_throttle_until = boot_elapsed + 0.45
            if boot_elapsed < self.arm_zero_throttle_until:
                self.rc_channels[2] = 1000

    def set_autopilot(self, mode: str, target_alt: float | None = None) -> None:
        with self.lock:
            self.autopilot_mode = mode
            self.mission_phase = "climb" if mode in ("mission1", "mission2") else "active"
            self.mission_timer = 0.0
            if mode in ("mission1", "mission2"):
                self.battery_mah_used = 0.0
            if target_alt is not None:
                self.target_alt = max(0.5, min(60.0, float(target_alt)))
            if mode in ("hover", "patrol", "mission1", "mission2"):
                self.rc_channels[5] = 1000  # ANGLE mode

    def update_parameters(self, motor_variant: str | None = None, airframe_mass_g: float | None = None) -> None:
        with self.lock:
            if motor_variant in MOTOR_PROFILES:
                self.motor_variant = str(motor_variant)
            if airframe_mass_g is not None:
                self.airframe_mass_g = max(80.0, min(1500.0, float(airframe_mass_g)))

    def _apply_autopilot_locked(self, dt: float, boot_elapsed: float) -> None:
        if self.autopilot_mode == "manual":
            return

        # 5.6s Betaflight BOOTGRACE bitmeden ARM switch kaldırılmaz
        if boot_elapsed < 5.6:
            self.rc_channels[0] = 1500
            self.rc_channels[1] = 1500
            self.rc_channels[2] = 1000
            self.rc_channels[3] = 1500
            self.rc_channels[4] = 1000
            self.rc_channels[5] = 1000
            return

        # Yeni ARM oluyorsa 0.45s boyunca gaz kesinlikle 1000'de tutulur (Betaflight THROTTLE korumasını geçmek için)
        if self.rc_channels[4] < 1700:
            self.rc_channels[0] = 1500
            self.rc_channels[1] = 1500
            self.rc_channels[2] = 1000
            self.rc_channels[3] = 1500
            self.rc_channels[4] = 1850
            self.rc_channels[5] = 1000
            self.arm_zero_throttle_until = boot_elapsed + 0.45
            return

        if boot_elapsed < self.arm_zero_throttle_until:
            self.rc_channels[0] = 1500
            self.rc_channels[1] = 1500
            self.rc_channels[2] = 1000
            self.rc_channels[3] = 1500
            return

        z = self.pos[2]
        vz = self.vel[2]

        # Hover gaz tahmini (m*g / (4 * F_max))^(1/1.65)
        f_max = (self.profile["max_thrust_g"] / 1000.0) * G
        hover_norm = (self.mass_kg * G / (4.0 * f_max)) ** (1.0 / 1.65)
        hover_pwm = 1000.0 + hover_norm * 1000.0

        if self.autopilot_mode == "land":
            if z <= 0.06 and abs(vz) < 0.25:
                self.rc_channels[0] = 1500
                self.rc_channels[1] = 1500
                self.rc_channels[2] = 1000
                self.rc_channels[3] = 1500
                self.rc_channels[4] = 1000  # DISARM
                self.autopilot_mode = "manual"
                return
            desired_vz = -0.75 if z > 0.4 else -0.30
            thr = hover_pwm + (desired_vz - vz) * 110.0
            self.rc_channels[0] = 1500
            self.rc_channels[1] = 1500
            self.rc_channels[2] = int(max(1040, min(1650, thr)))
            self.rc_channels[3] = 1500
            return

        # İrtifa PD kontrolcüsü (hover, patrol, mission1, mission2)
        if self.autopilot_mode == "mission1":
            # Görev 1: Olduğu yerde 10m'ye gerçekçi hızda (~1.3 m/s) yüksel -> 2.0s hover -> yumuşak iniş (~0.8 m/s)
            if self.mission_phase == "climb":
                self.rc_channels[5] = 1000
                self.rc_channels[0] = 1500
                self.rc_channels[1] = 1500
                self.rc_channels[3] = 1500
                desired_vz = min(1.35, max(0.25, (10.0 - z) * 0.65))
                self.rc_channels[2] = int(max(1080, min(1680, hover_pwm + (desired_vz - vz) * 120.0)))
                if z >= 9.85 and abs(vz) < 0.35:
                    self.mission_phase = "hold"
                    self.mission_timer = 0.0
            elif self.mission_phase == "hold":
                self.mission_timer += dt
                alt_err = 10.0 - z
                self.rc_channels[2] = int(max(1080, min(1680, hover_pwm + alt_err * 85.0 - vz * 115.0)))
                if self.mission_timer >= 2.0:
                    self.autopilot_mode = "land"
                    self.mission_phase = "land"
            return

        if self.autopilot_mode == "mission2":
            # Görev 2: 10m yüksel -> 70° aşağı dalış + sola yatış (3.5m'ye kadar) -> düzle & TAM ~500m ileri -> dur & in
            rot = quat_to_rotmat(self.quat)
            v_fwd = rot[0][0] * self.vel[0] + rot[1][0] * self.vel[1]
            v_left = rot[0][1] * self.vel[0] + rot[1][1] * self.vel[1]
            speed_h = math.hypot(self.vel[0], self.vel[1])
            if self.mission_phase == "climb":
                self.rc_channels[5] = 1000  # ANGLE
                alt_err = 10.0 - z
                self.rc_channels[0] = int(max(1420, min(1580, 1500.0 + v_left * 35.0)))
                self.rc_channels[1] = int(max(1420, min(1580, 1500.0 - v_fwd * 35.0)))
                self.rc_channels[3] = 1500
                self.rc_channels[2] = int(max(1120, min(1900, hover_pwm + alt_err * 105.0 - vz * 105.0)))
                if z >= 9.6:
                    self.mission_phase = "dive70"
                    self.mission_timer = 0.0
            elif self.mission_phase == "dive70":
                # ACRO moduna geçip ~70° burun aşağı dalış + sola yatış (Roll < 0)
                self.mission_timer += dt
                self.rc_channels[5] = 1900  # ACRO
                rpy = quat_flu_enu_to_bf_rpy_deg(self.quat)
                pitch_deg, roll_deg = rpy[1], rpy[0]
                self.rc_channels[1] = int(max(1500, min(1860, 1500 + (70.0 - pitch_deg) * 6.0)))
                self.rc_channels[0] = int(max(1220, min(1500, 1500 + (-22.0 - roll_deg) * 5.0)))
                self.rc_channels[3] = 1500
                self.rc_channels[2] = 1540
                if z <= 4.2 or self.mission_timer >= 1.1:
                    self.mission_phase = "cruise500"
                    self.mission_timer = 0.0
            elif self.mission_phase == "cruise500":
                # Kendini düzle (ANGLE) ve 500m hedefe doğru hızlan (~22-30 m/s)
                self.rc_channels[5] = 1000
                alt_err = 4.2 - z
                rem = 500.0 - self.horiz_distance_m
                # Mesafeye göre hız profili: kalan mesafe azaldıkça yumuşak frenleme -> tam 500m'de durur
                target_spd = min(30.0, max(2.0, math.sqrt(max(0.0, rem) * 3.8)))
                spd_err = target_spd - v_fwd
                self.rc_channels[0] = int(max(1400, min(1600, 1500.0 + v_left * 35.0)))
                self.rc_channels[1] = int(max(1150, min(1880, 1500.0 + spd_err * 24.0)))
                self.rc_channels[3] = 1500
                self.rc_channels[2] = int(max(1180, min(1850, hover_pwm + 60.0 + alt_err * 95.0 - vz * 115.0)))
                if self.horiz_distance_m >= 485.0 or (rem < 25.0 and speed_h < 3.0):
                    self.mission_phase = "brake"
                    self.mission_timer = 0.0
            elif self.mission_phase == "brake":
                self.mission_timer += dt
                self.rc_channels[5] = 1000
                alt_err = 3.5 - z
                self.rc_channels[0] = int(max(1300, min(1700, 1500.0 + v_left * 55.0)))
                self.rc_channels[1] = int(max(1100, min(1700, 1500.0 - v_fwd * 65.0)))
                self.rc_channels[3] = 1500
                self.rc_channels[2] = int(max(1100, min(1850, hover_pwm + alt_err * 95.0 - vz * 115.0)))
                if speed_h < 1.2 or self.mission_timer >= 3.0:
                    self.autopilot_mode = "land"
                    self.mission_phase = "land"
            return

        alt_err = self.target_alt - z
        thr = hover_pwm + alt_err * 95.0 - vz * 115.0
        self.rc_channels[2] = int(max(1080, min(1780, thr)))

        if self.autopilot_mode == "hover":
            # Konum sönümleme (rüzgarsız sabit hover)
            rot = quat_to_rotmat(self.quat)
            # FLU ileri hız ve sol hız
            v_fwd = rot[0][0] * self.vel[0] + rot[1][0] * self.vel[1]
            v_left = rot[0][1] * self.vel[0] + rot[1][1] * self.vel[1]
            self.rc_channels[1] = int(max(1380, min(1620, 1500.0 - v_fwd * 45.0)))
            self.rc_channels[0] = int(max(1380, min(1620, 1500.0 + v_left * 45.0)))
            self.rc_channels[3] = 1500
        elif self.autopilot_mode == "patrol":
            # Avcı Drone Halka/Sekiz Devriyesi: irtifa korurken yumuşak ileri uçuş + koordineli dönüş
            self.patrol_phase += dt * 0.55
            self.rc_channels[1] = 1575  # İleri eğim (ANGLE modunda ~8 derece burun aşağı -> ileri hız)
            self.rc_channels[0] = int(1500.0 + 95.0 * math.sin(self.patrol_phase))
            self.rc_channels[3] = int(1500.0 + 85.0 * math.sin(self.patrol_phase))

    def _physics_loop(self) -> None:
        sock_pwm = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock_pwm.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock_pwm.bind(("127.0.0.1", 9002))
        sock_pwm.setblocking(False)

        sock_out = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        time.sleep(0.35)

        dt = 0.002  # 500 Hz
        tau_motor = 0.018  # 18 ms fırçasız motor mekanik zaman sabiti
        alpha_m = dt / (tau_motor + dt)
        step = 0
        next_tick = time.monotonic()

        while self.running:
            step += 1
            boot_elapsed = time.monotonic() - self.boot_monotonic

            # Betaflight SITL'den en güncel motor PWM paketini oku
            latest_pwm = None
            while True:
                try:
                    data, _ = sock_pwm.recvfrom(64)
                    if len(data) == 16:
                        latest_pwm = struct.unpack("<4f", data)
                except BlockingIOError:
                    break

            with self.lock:
                self.t_sim += dt
                if latest_pwm is not None:
                    for i in range(4):
                        val = latest_pwm[i]
                        if not math.isfinite(val):
                            val = 0.0
                        self.motors_cmd[i] = max(0.0, min(1.0, val))

                self._apply_autopilot_locked(dt, boot_elapsed)

                # 50 Hz RC gönderimi
                if step % 10 == 0:
                    rc_pkt = struct.pack("<d16H", self.t_sim, *self.rc_channels)
                    sock_out.sendto(rc_pkt, ("127.0.0.1", 9004))

                # Motor birinci derece dinamik ve itki hesabı
                prof = self.profile
                f_max = (prof["max_thrust_g"] / 1000.0) * G
                forces = [0.0, 0.0, 0.0, 0.0]
                total_current = 0.45  # FC + VTX + GPS + RX taban akımı (A)
                for i in range(4):
                    self.motors_actual[i] += alpha_m * (self.motors_cmd[i] - self.motors_actual[i])
                    m_val = max(0.0, min(1.0, self.motors_actual[i]))
                    forces[i] = (m_val ** 1.65) * f_max
                    total_current += (m_val ** 1.85) * prof["max_current_a"]

                self.battery_mah_used += (total_current * 1000.0) * (dt / 3600.0)
                total_thrust = sum(forces)

                # Betaflight QuadX: m0=REAR_R(CW), m1=FRONT_R(CCW), m2=REAR_L(CCW), m3=FRONT_L(CW)
                # FLU gövde torkları (x=İleri, y=Sol, z=Yukarı):
                tau_x = self.arm_y * (-forces[0] - forces[1] + forces[2] + forces[3]) - self.angular_drag * self.omega_flu[0]
                tau_y = self.arm_x * (+forces[0] - forces[1] + forces[2] - forces[3]) - self.angular_drag * self.omega_flu[1]
                tau_z = self.yaw_torque_coeff * (+forces[0] - forces[1] - forces[2] + forces[3]) - self.angular_drag * self.omega_flu[2]

                # Euler katı cisim açısal ivme denklemleri
                wx, wy, wz = self.omega_flu
                dwx = (tau_x - (self.izz - self.iyy) * wy * wz) / self.ixx
                dwy = (tau_y - (self.ixx - self.izz) * wz * wx) / self.iyy
                dwz = (tau_z - (self.iyy - self.ixx) * wx * wy) / self.izz

                wx = max(-30.0, min(30.0, wx + dwx * dt))
                wy = max(-30.0, min(30.0, wy + dwy * dt))
                wz = max(-25.0, min(25.0, wz + dwz * dt))

                # Kuaterniyon integrasyonu (FLU -> ENU)
                dq = quat_mul(self.quat, (0.0, 0.5 * wx * dt, 0.5 * wy * dt, 0.5 * wz * dt))
                self.quat = quat_norm((
                    self.quat[0] + dq[0],
                    self.quat[1] + dq[1],
                    self.quat[2] + dq[2],
                    self.quat[3] + dq[3],
                ))

                rot = quat_to_rotmat(self.quat)
                mass = self.mass_kg
                # Gövde +Z yönündeki toplam itkinin ENU dünyasındaki bileşenleri
                fx_enu = rot[0][2] * total_thrust - 0.08 * self.vel[0]
                fy_enu = rot[1][2] * total_thrust - 0.08 * self.vel[1]
                fz_enu = rot[2][2] * total_thrust - mass * G - 0.14 * self.vel[2]

                ax_enu = fx_enu / mass
                ay_enu = fy_enu / mass
                az_enu = fz_enu / mass

                # Yer düzlemi (z = 0) temas kısıtı
                if self.pos[2] <= 0.0 and az_enu <= 0.0 and self.vel[2] <= 0.0:
                    self.pos[2] = 0.0
                    self.vel = [0.0, 0.0, 0.0]
                    ax_enu, ay_enu, az_enu = 0.0, 0.0, 0.0
                    wx *= 0.7
                    wy *= 0.7
                    wz *= 0.7
                    # Yerdeyken eğimi sönümle
                    rpy = quat_flu_enu_to_bf_rpy_deg(self.quat)
                    if abs(rpy[0]) > 0.2 or abs(rpy[1]) > 0.2:
                        yaw_rad = -rpy[2] * DEG2RAD + math.pi / 2.0
                        self.quat = (math.cos(yaw_rad * 0.5), 0.0, 0.0, math.sin(yaw_rad * 0.5))
                else:
                    self.vel[0] += ax_enu * dt
                    self.vel[1] += ay_enu * dt
                    self.vel[2] += az_enu * dt
                    dx = self.vel[0] * dt
                    dy = self.vel[1] * dt
                    self.pos[0] += dx
                    self.pos[1] += dy
                    self.pos[2] += self.vel[2] * dt
                    self.horiz_distance_m += math.hypot(dx, dy)
                    if self.pos[2] < 0.0:
                        self.pos[2] = 0.0
                        if self.vel[2] < 0.0:
                            self.vel[2] = 0.0

                self.omega_flu = [wx, wy, wz]

                # İvmeölçer özgül kuvveti: f_proper_ENU = [ax, ay, az + g] -> FLU: R^T @ f_proper_ENU -> FRD
                px, py, pz = ax_enu, ay_enu, az_enu + G
                f_flu_x = rot[0][0] * px + rot[1][0] * py + rot[2][0] * pz
                f_flu_y = rot[0][1] * px + rot[1][1] * py + rot[2][1] * pz
                f_flu_z = rot[0][2] * px + rot[1][2] * py + rot[2][2] * pz

                # Gazebo BetaflightPlugin uyumlu FRD sensör paketi
                gyro_frd = (wx, -wy, -wz)
                acc_frd = (f_flu_x, -f_flu_y, -f_flu_z)
                q_plugin = (self.quat[0], self.quat[1], -self.quat[2], -self.quat[3])

                # ENU metre -> GPS derece (Gazebo Harmonic aynalamasını telafi etmek için -delta gönderilir; sitl.c 2*origin - lat yapar)
                dlat = self.pos[1] / 111320.0
                dlon = self.pos[0] / (111320.0 * math.cos(self.origin_lat * DEG2RAD))
                sim_lat = self.origin_lat - dlat
                sim_lon = self.origin_lon - dlon

                fdm_pkt = struct.pack(
                    "<18d",
                    self.t_sim,
                    gyro_frd[0], gyro_frd[1], gyro_frd[2],
                    acc_frd[0], acc_frd[1], acc_frd[2],
                    q_plugin[0], q_plugin[1], q_plugin[2], q_plugin[3],
                    self.vel[0], self.vel[1], self.vel[2],
                    sim_lon, sim_lat, self.pos[2],
                    101325.0,
                )
                sock_out.sendto(fdm_pkt, ("127.0.0.1", 9003))

            next_tick += dt
            sleep_for = next_tick - time.monotonic()
            if sleep_for > 0:
                time.sleep(sleep_for)
            elif sleep_for < -0.05:
                next_tick = time.monotonic()

    def snapshot(self) -> dict[str, Any]:
        with self.lock:
            boot_elapsed = time.monotonic() - self.boot_monotonic if self.boot_monotonic else 0.0
            boot_ready = boot_elapsed >= 5.2
            rpy = quat_flu_enu_to_bf_rpy_deg(self.quat)
            prof = self.profile
            motors = [round(m, 4) for m in self.motors_actual]
            rpms = [int(round(m * prof["max_rpm"])) for m in self.motors_actual]
            total_current = 0.45 + sum((m ** 1.85) * prof["max_current_a"] for m in self.motors_actual)
            soc = max(0.0, 1.0 - self.battery_mah_used / 1600.0)
            voltage = max(19.8, (25.2 - (1.0 - soc) * 3.6) - total_current * 0.018)
            armed = boot_ready and self.rc_channels[4] >= 1700 and any(m > 0.005 for m in self.motors_cmd)
            aux2 = self.rc_channels[5]
            flight_mode = "ANGLE" if aux2 < 1350 else ("HORIZON" if aux2 < 1750 else "ACRO")
            speed_h = math.hypot(self.vel[0], self.vel[1])
            speed_3d = math.hypot(*self.vel)
            return {
                "t": round(self.t_sim, 2),
                "boot_ready": boot_ready,
                "boot_remaining_s": round(max(0.0, 5.2 - boot_elapsed), 1),
                "armed": armed,
                "mode": flight_mode,
                "autopilot": self.autopilot_mode,
                "pos_enu": [round(self.pos[0], 3), round(self.pos[1], 3), round(self.pos[2], 3)],
                "vel_enu": [round(self.vel[0], 3), round(self.vel[1], 3), round(self.vel[2], 3)],
                "quat_flu_enu": [round(c, 5) for c in self.quat],
                "rpy_deg": [round(rpy[0], 2), round(rpy[1], 2), round(rpy[2], 2)],
                "altitude_m": round(self.pos[2], 2),
                "distance_m": round(self.horiz_distance_m, 1),
                "mission_phase": self.mission_phase,
                "speed_ms": round(speed_h, 2),
                "horizontal_speed_ms": round(speed_h, 2),
                "speed_3d_ms": round(speed_3d, 2),
                "speed_3d_kmh": round(speed_3d * 3.6, 2),
                "vspeed_ms": round(self.vel[2], 2),
                "physical_model_status": "unvalidated",
                "motor_geometry_source": "legacy_fixed_quad_x",
                "motors": motors,
                "rpm": rpms,
                "rc": self.rc_channels[:8],
                "battery_v": round(voltage, 2),
                "current_a": round(total_current, 1),
                "mah_used": int(round(self.battery_mah_used)),
                "mass_g": round(self.mass_kg * 1000.0, 1),
                "airframe_mass_g": round(self.airframe_mass_g, 1),
                "motor_variant": self.motor_variant,
                "max_thrust_total_g": round(4.0 * prof["max_thrust_g"], 0),
                "stl_volumes_cm3": STL_VOLUMES_CM3,
            }


# --- Saf Python RFC 6455 Asyncio WebSocket Yardımcıları (Sıfır dış pip bağımlılığı) ---

WS_GUID = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"


async def ws_handshake(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> str | None:
    req = await reader.readuntil(b"\r\n\r\n")
    lines = req.decode("latin1").split("\r\n")
    headers: dict[str, str] = {}
    for ln in lines[1:]:
        if ":" in ln:
            k, v = ln.split(":", 1)
            headers[k.strip().lower()] = v.strip()
    key = headers.get("sec-websocket-key")
    if not key:
        writer.close()
        return None
    accept = base64.b64encode(hashlib.sha1((key + WS_GUID).encode("ascii")).digest()).decode("ascii")
    proto_hdr = ""
    req_proto = headers.get("sec-websocket-protocol", "")
    if "binary" in [p.strip() for p in req_proto.split(",")]:
        proto_hdr = "Sec-WebSocket-Protocol: binary\r\n"
    resp = (
        "HTTP/1.1 101 Switching Protocols\r\n"
        "Upgrade: websocket\r\n"
        "Connection: Upgrade\r\n"
        f"Sec-WebSocket-Accept: {accept}\r\n"
        f"{proto_hdr}\r\n"
    )
    writer.write(resp.encode("ascii"))
    await writer.drain()
    return lines[0]


async def ws_read_frame(reader: asyncio.StreamReader) -> tuple[int, bytes] | None:
    try:
        hdr = await reader.readexactly(2)
    except (asyncio.IncompleteReadError, ConnectionError):
        return None
    b1, b2 = hdr[0], hdr[1]
    opcode = b1 & 0x0F
    masked = bool(b2 & 0x80)
    length = b2 & 0x7F
    if length == 126:
        length = struct.unpack("!H", await reader.readexactly(2))[0]
    elif length == 127:
        length = struct.unpack("!Q", await reader.readexactly(8))[0]
    mask = await reader.readexactly(4) if masked else b""
    payload = await reader.readexactly(length)
    if masked:
        payload = bytes(b ^ mask[i & 3] for i, b in enumerate(payload))
    return opcode, payload


def ws_encode_frame(opcode: int, payload: bytes) -> bytes:
    n = len(payload)
    out = bytearray([0x80 | opcode])
    if n < 126:
        out.append(n)
    elif n < 65536:
        out.append(126)
        out.extend(struct.pack("!H", n))
    else:
        out.append(127)
        out.extend(struct.pack("!Q", n))
    out.extend(payload)
    return bytes(out)


async def handle_msp_ws_bridge(reader: asyncio.StreamReader, writer: asyncio.StreamWriter, sitl_tcp_port: int = 5761) -> None:
    """ws://127.0.0.1:5760 <-> tcp://127.0.0.1:5761 (Betaflight App WebSocket.ts MSP binary köprüsü)."""
    try:
        if not await ws_handshake(reader, writer):
            return
        tcp_reader, tcp_writer = await asyncio.open_connection("127.0.0.1", sitl_tcp_port)
    except Exception:
        writer.close()
        return

    async def ws_to_tcp() -> None:
        while True:
            frame = await ws_read_frame(reader)
            if frame is None:
                break
            opcode, data = frame
            if opcode == 0x8:  # Close
                break
            elif opcode == 0x9:  # Ping
                writer.write(ws_encode_frame(0xA, data))
                await writer.drain()
            elif opcode in (0x1, 0x2):
                tcp_writer.write(data)
                await tcp_writer.drain()

    async def tcp_to_ws() -> None:
        while True:
            chunk = await tcp_reader.read(4096)
            if not chunk:
                break
            writer.write(ws_encode_frame(0x2, chunk))
            await writer.drain()

    tasks = [asyncio.create_task(ws_to_tcp()), asyncio.create_task(tcp_to_ws())]
    _, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
    for p in pending:
        p.cancel()
    tcp_writer.close()
    writer.close()


async def handle_telemetry_ws(engine: AvciDronePhysicsEngine, reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
    """ws://127.0.0.1:5765 — 60 Hz JSON telemetri yayını ve kumanda/otopilot komut alıcısı."""
    try:
        if not await ws_handshake(reader, writer):
            return
    except Exception:
        writer.close()
        return

    async def sender() -> None:
        while True:
            snap = engine.snapshot()
            payload = json.dumps(snap, separators=(",", ":")).encode("utf-8")
            writer.write(ws_encode_frame(0x1, payload))
            await writer.drain()
            await asyncio.sleep(1.0 / 60.0)

    async def receiver() -> None:
        while True:
            frame = await ws_read_frame(reader)
            if frame is None:
                break
            opcode, data = frame
            if opcode == 0x8:
                break
            elif opcode == 0x9:
                writer.write(ws_encode_frame(0xA, data))
                await writer.drain()
            elif opcode == 0x1:
                try:
                    msg = json.loads(data.decode("utf-8"))
                except Exception:
                    continue
                cmd = msg.get("cmd")
                if cmd == "rc":
                    engine.set_rc(msg)
                elif cmd == "autopilot":
                    engine.set_autopilot(str(msg.get("mode", "manual")), msg.get("target_alt"))
                elif cmd == "reset":
                    engine.reset_pose()
                elif cmd == "params":
                    engine.update_parameters(msg.get("motor_variant"), msg.get("airframe_mass_g"))

    tasks = [asyncio.create_task(sender()), asyncio.create_task(receiver())]
    _, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
    for p in pending:
        p.cancel()
    writer.close()


def start_static_http(app_dir: Path, http_port: int) -> ThreadingHTTPServer:
    class QuietHandler(SimpleHTTPRequestHandler):
        def log_message(self, fmt: str, *args: Any) -> None:
            pass

    srv = ThreadingHTTPServer(("127.0.0.1", http_port), partial(QuietHandler, directory=str(app_dir)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


async def async_main(args: argparse.Namespace) -> None:
    sitl_bin = Path(args.sitl_binary).resolve()
    if not sitl_bin.exists():
        raise FileNotFoundError(f"betaflight_SITL.elf bulunamadı: {sitl_bin}")

    workdir = Path(args.workdir).resolve() if args.workdir else Path(tempfile.mkdtemp(prefix="avci_bf_sitl_"))
    engine = AvciDronePhysicsEngine(sitl_bin, workdir=workdir, motor_variant=args.motor_variant)
    engine.start()

    http_srv = None
    if args.app_dir and Path(args.app_dir).exists():
        http_srv = start_static_http(Path(args.app_dir).resolve(), args.http_port)

    msp_server = await asyncio.start_server(
        lambda r, w: handle_msp_ws_bridge(r, w, 5761), "127.0.0.1", args.msp_ws_port
    )
    tel_server = await asyncio.start_server(
        lambda r, w: handle_telemetry_ws(engine, r, w), "127.0.0.1", args.telemetry_ws_port
    )

    print(f"[AVCI-SITL] Betaflight App : http://127.0.0.1:{args.http_port}", flush=True)
    print(f"[AVCI-SITL] MSP WebSocket  : ws://127.0.0.1:{args.msp_ws_port} -> tcp://127.0.0.1:5761", flush=True)
    print(f"[AVCI-SITL] Ucus Telemetri : ws://127.0.0.1:{args.telemetry_ws_port}", flush=True)

    if not args.no_browser and http_srv is not None:
        url = f"http://127.0.0.1:{args.http_port}"
        chrome = shutil.which("google-chrome")
        if chrome:
            subprocess.Popen([chrome, f"--app={url}"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    stop_ev = asyncio.Event()
    loop = asyncio.get_running_loop()
    for sig in (signal.SIGINT, signal.SIGTERM):
        loop.add_signal_handler(sig, stop_ev.set)

    try:
        await stop_ev.wait()
    finally:
        msp_server.close()
        tel_server.close()
        if http_srv:
            http_srv.shutdown()
        engine.stop()


def main() -> None:
    default_root = Path(__file__).resolve().parent
    default_sitl = Path("/home/em-rhan/Documents/Codex/2026-12-18/new-chat/work/betaflight-firmware/obj/main/betaflight_SITL.elf")
    default_app = Path("/home/em-rhan/Documents/Codex/2026-12-18/new-chat/outputs/betaflight-model/uygulama")

    parser = argparse.ArgumentParser(description="Avcı Drone Betaflight SITL 6-DOF Uçuş Sunucusu")
    parser.add_argument("--sitl-binary", default=str(default_sitl if default_sitl.exists() else default_root / "bin/betaflight_SITL.elf"))
    parser.add_argument("--app-dir", default=str(default_app))
    parser.add_argument("--workdir", default="")
    parser.add_argument("--http-port", type=int, default=8090)
    parser.add_argument("--msp-ws-port", type=int, default=6761)
    parser.add_argument("--telemetry-ws-port", type=int, default=5765)
    parser.add_argument("--motor-variant", choices=["1960kv", "1860kv"], default="1960kv")
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()
    asyncio.run(async_main(args))


if __name__ == "__main__":
    main()
