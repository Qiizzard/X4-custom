"""V1 host checks for the firmware's literal barcode tables, independent of UI."""
from pathlib import Path
import re
import unittest

SOURCE = (Path(__file__).resolve().parents[2] /
          "src/activities/apps/barcode/BarcodeActivity.cpp").read_text(encoding="utf-8")
SOURCE = re.sub(r"//[^\n]*", "", SOURCE)


def table(name):
    body = re.search(rf"\b{name}\b[^=]*=\s*([^;]+);", SOURCE)[1]
    return [int(token, 0) for token in re.findall(r"0b[01]+|\d+", body)]


class BarcodeTables(unittest.TestCase):
    def test_code128_symbol_structure(self):
        widths = table("CODE128_PATTERNS")
        self.assertEqual(len(widths), 107 * 6)
        rows = [tuple(widths[i:i+6]) for i in range(0, len(widths), 6)]
        self.assertEqual(len(set(rows)), 107)
        self.assertEqual(rows[104], (2, 1, 1, 2, 1, 4))  # Start B
        self.assertEqual(rows[106], (2, 3, 3, 1, 1, 1))  # Renderer adds final bar
        for index, row in enumerate(rows):
            with self.subTest(symbol=index):
                self.assertTrue(all(1 <= w <= 4 for w in row))
                self.assertEqual(sum(row), 11)
                self.assertEqual(sum(row[::2]) % 2, 0)

    def test_code39_alphabet_and_guard(self):
        chars = re.search(r'CODE39_CHARS\[\]\s*=\s*"([^"]+)"', SOURCE)[1]
        self.assertEqual(chars, "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ-. $/+%")
        values = table("CODE39_PATTERNS")
        self.assertEqual(len(values), len(chars))
        self.assertEqual(table("CODE39_STAR"), [0x094])
        self.assertEqual(len(set(values + [0x094])), 44)
        for char, value in zip(chars, values):
            with self.subTest(char=char):
                self.assertLess(value, 512)
                self.assertEqual(bin(value).count("1"), 3)

    def test_ean13_digits_and_leading_parity(self):
        left = [13, 25, 19, 61, 35, 49, 47, 59, 55, 11]
        right = [127 ^ value for value in left]
        self.assertEqual(table("EAN13_L"), left)
        self.assertEqual(table("EAN13_R"), right)
        self.assertEqual(table("EAN13_G"), [int(f"{v:07b}"[::-1], 2) for v in right])
        self.assertEqual(table("EAN13_PARITY"), [0, 11, 13, 14, 19, 25, 28, 21, 22, 26])


if __name__ == "__main__":
    unittest.main()
