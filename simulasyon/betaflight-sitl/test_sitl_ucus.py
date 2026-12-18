#!/usr/bin/env python3
"""Avcı Drone Betaflight SITL 6-DOF fizik ve kuaterniyon birim/entegrasyon testleri."""

from __future__ import annotations

import math
import tempfile
import time
import unittest
from pathlib import Path

from sitl_ucus_sunucusu import (
    MOTOR_PROFILES,
    STL_VOLUMES_CM3,
    AvciDronePhysicsEngine,
    quat_flu_enu_to_bf_rpy_deg,
    quat_norm,
)


class AvciSitlPhysicsTests(unittest.TestCase):
    def test_velocity_metrics_keep_vertical_direction_and_convert_units(self) -> None:
        with tempfile.TemporaryDirectory(prefix="avci_velocity_units_") as directory:
            engine = AvciDronePhysicsEngine(Path(__file__), Path(directory))
            for sign in (1.0, -1.0):
                engine.vel = [3.0 * sign, 4.0 * sign, 12.0 * sign]
                snapshot = engine.snapshot()
                self.assertEqual(snapshot["horizontal_speed_ms"], 5.0)
                self.assertEqual(snapshot["speed_ms"], 5.0)
                self.assertEqual(snapshot["speed_3d_ms"], 13.0)
                self.assertEqual(snapshot["speed_3d_kmh"], 46.8)
                self.assertEqual(snapshot["vspeed_ms"], 12.0 * sign)
                self.assertEqual(snapshot["physical_model_status"], "unvalidated")

    def test_stl_and_motor_inventory(self) -> None:
        self.assertEqual(len(STL_VOLUMES_CM3), 6)
        self.assertAlmostEqual(sum(STL_VOLUMES_CM3.values()), 425.03, places=1)
        self.assertEqual(MOTOR_PROFILES["1960kv"]["max_thrust_g"], 1760.0)
        self.assertEqual(MOTOR_PROFILES["1860kv"]["max_thrust_g"], 1670.0)

    def test_north_level_quaternion_gives_zero_rpy(self) -> None:
        k = math.sqrt(0.5)
        roll, pitch, heading = quat_flu_enu_to_bf_rpy_deg(quat_norm((k, 0.0, 0.0, k)))
        self.assertAlmostEqual(roll, 0.0, places=3)
        self.assertAlmostEqual(pitch, 0.0, places=3)
        self.assertTrue(heading < 1e-3 or abs(heading - 360.0) < 1e-3)

    def test_live_sitl_hover_if_binary_present(self) -> None:
        sitl_bin = Path("/home/em-rhan/Documents/Codex/2026-12-18/new-chat/work/betaflight-firmware/obj/main/betaflight_SITL.elf")
        if not sitl_bin.exists():
            self.skipTest("betaflight_SITL.elf bu ortamda derlenmemiş")
        workdir = Path(tempfile.mkdtemp(prefix="avci_sitl_ut_"))
        engine = AvciDronePhysicsEngine(sitl_bin, workdir=workdir, motor_variant="1960kv")
        engine.start()
        try:
            engine.set_autopilot("hover", target_alt=2.2)
            time.sleep(7.5)
            snap = engine.snapshot()
            self.assertTrue(snap["boot_ready"])
            self.assertTrue(snap["armed"])
            self.assertGreater(snap["altitude_m"], 0.8)
            self.assertLess(abs(snap["rpy_deg"][0]), 5.0)
            self.assertLess(abs(snap["rpy_deg"][1]), 5.0)
        finally:
            engine.stop()


if __name__ == "__main__":
    unittest.main()
