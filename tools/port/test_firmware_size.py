"""Exercise the existing PlatformIO flash gate without building or flashing."""
import contextlib
import io
import os
from pathlib import Path
import runpy
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
with contextlib.redirect_stderr(io.StringIO()):
    GATE = runpy.run_path(str(ROOT / "scripts/check_firmware_size.py"))


class FakeEnv(dict):
    def GetProjectOption(self, name):
        return {
            "board_build.partitions": "partitions.csv",
            "custom_flash_reserve_bytes": self.get("reserve", "256K"),
        }.get(name)

    def Exit(self, code):
        raise SystemExit(code)


class FirmwareSizeTest(unittest.TestCase):
    def test_mixed_partition_types_enforce_smallest_sdk_app(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            firmware = root / "firmware.bin"
            with firmware.open("wb") as stream:
                stream.truncate(1024 * 1024 + 1)
            for kind in ("APP", "0", "0x00"):
                with self.subTest(kind=kind):
                    (root / "partitions.csv").write_text(
                        "data,0x01,nvs,0x9000,20K\n"
                        "large,app,ota_0,0x10000,2M\n"
                        f"small,{kind},ota_1,0x210000,1M\n"
                    )
                    output = io.StringIO()
                    with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
                        with self.assertRaises(SystemExit) as raised:
                            GATE["check_firmware_size"]([], [firmware], FakeEnv(PROJECT_DIR=directory))
                    self.assertEqual(raised.exception.code, 1)
                    self.assertIn("over by 1 bytes", output.getvalue())

    def test_invalid_inputs_never_report_a_fit(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "partitions.csv").write_text("a,app,ota_0,0x10000,1M\n")
            firmware = root / "firmware.bin"
            for payload, reserve, marker in (
                (b"", "0", "Empty firmware"),
                (b"test", "-1", "Invalid flash reserve"),
                (b"test", "256KB", "Invalid flash reserve"),
            ):
                with self.subTest(reserve=reserve):
                    firmware.write_bytes(payload)
                    output = io.StringIO()
                    env = FakeEnv(PROJECT_DIR=directory, reserve=reserve)
                    with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
                        with self.assertRaises(SystemExit) as raised:
                            GATE["check_firmware_size"]([], [firmware], env)
                    self.assertEqual(raised.exception.code, 1)
                    self.assertIn(marker, output.getvalue())
                    self.assertNotIn("image fits", output.getvalue())

    def test_fit_reserve_and_overflow_use_smallest_app_slot(self):
        cases = (
            ("fits", 700000, False, 0, "bytes free"),
            ("exact reserve strict", 786432, True, 0, "262144 bytes free"),
            ("one byte below reserve", 786433, True, 1, "FLASH HEADROOM LOW"),
            ("reserve warning", 900000, False, 0, "WARNING: FLASH HEADROOM LOW"),
            ("strict reserve", 900000, True, 1, "FLASH HEADROOM LOW"),
            ("oversized", 1048577, False, 1, "over by 1 bytes"),
            ("exact slot", 1048576, False, 0, "0 bytes free"),
        )
        with tempfile.TemporaryDirectory(prefix="crossink-flash-gate-") as directory:
            root = Path(directory)
            # Unequal OTA slots catch use of the larger slot; a non-app row
            # must not lower the image limit. Exercise hex and unit parsing.
            (root / "partitions.csv").write_text(
                "nvs,data,nvs,0x9000,0x5000\n"
                "a,app,ota_0,0x10000,1M\n"
                "b,app,ota_1,0x110000,2M\n"
            )
            firmware = root / "firmware.bin"
            env = FakeEnv(PROJECT_DIR=directory)
            for label, size, strict, expected, marker in cases:
                with self.subTest(label=label):
                    with firmware.open("wb") as stream:
                        stream.truncate(size)
                    output = io.StringIO()
                    code = 0
                    with patch.dict(os.environ, {"CROSSINK_FLASH_FAIL_UNDER_RESERVE": "1" if strict else "0"}):
                        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
                            try:
                                GATE["check_firmware_size"]([], [firmware], env)
                            except SystemExit as error:
                                code = error.code
                    self.assertEqual(code, expected, output.getvalue())
                    self.assertIn(marker, output.getvalue())

    def test_missing_or_non_app_partition_table_fails_closed(self):
        with tempfile.TemporaryDirectory(prefix="crossink-flash-gate-") as directory:
            root = Path(directory)
            firmware = root / "firmware.bin"
            firmware.write_bytes(b"test")
            table = root / "partitions.csv"
            for contents, marker in (
                (None, "Unable to find partition table"),
                ("", "No app partition found"),
                ("nvs,data,nvs,0x9000,20K\n", "No app partition found"),
            ):
                with self.subTest(contents=contents):
                    if contents is not None:
                        table.write_text(contents)
                    output = io.StringIO()
                    with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
                        with self.assertRaises(SystemExit) as raised:
                            GATE["check_firmware_size"]([], [firmware], FakeEnv(PROJECT_DIR=directory))
                    self.assertEqual(raised.exception.code, 1)
                    self.assertIn(marker, output.getvalue())


if __name__ == "__main__":
    unittest.main()
