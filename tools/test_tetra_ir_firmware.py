#!/usr/bin/env python3
"""Regression checks for the Tetra2Go IR-specific firmware variant."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SET_CPP = (ROOT / "wled00" / "set.cpp").read_text()
OVERRIDE = (ROOT / "platformio_override.ini").read_text()


class TetraIRFirmwareTests(unittest.TestCase):
    def test_ir_variant_defaults_to_gpio4_and_44_key_remote(self):
        match = re.search(r"\[env:tetra2go_esp32_ir\](.*?)(?=\n\[env:|\Z)", OVERRIDE, re.S)
        self.assertIsNotNone(match)
        if match is None:
            self.fail("Tetra2Go IR PlatformIO environment is missing")
        body = match.group(1)
        self.assertIn('-D IRPIN=4', body)
        self.assertIn('-D IRTYPE=4', body)
        self.assertIn('-D WLED_REBOOT_AFTER_LED_CONFIG', body)
        self.assertIn('-D WLED_RELEASE_NAME=\\"Tetra2Go-IR\\"', body)

    def test_reboot_workaround_is_compiled_only_when_enabled(self):
        self.assertIn('#ifdef WLED_REBOOT_AFTER_LED_CONFIG', SET_CPP)
        self.assertIn('if (busesChanged) doReboot = true;', SET_CPP)


if __name__ == "__main__":
    unittest.main()
