"""Compile the device request path with offline dependencies. No network access."""
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]


def test_http_client():
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        for header in ("Arduino", "Logging", "Memory", "RadioManager", "esp_crt_bundle", "esp_http_client"):
            (directory / (header + ".h")).touch()
        binary = directory / "http-test"
        subprocess.run(["c++", "-std=c++17", "-I", directory, "-I", ROOT / "src/network",
                        Path(__file__).with_name("http_client_fixture.cpp"), "-o", binary], check=True)
        subprocess.run([binary], check=True, timeout=10)


if __name__ == "__main__":
    test_http_client()
