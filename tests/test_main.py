import sys
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.main import tinh_diem_trung_binh, xep_loai


class TestQuanLyDiem(unittest.TestCase):
    def test_tinh_diem_trung_binh_hop_le(self):
        self.assertAlmostEqual(tinh_diem_trung_binh(8.0, 7.5), 7.75)
        self.assertAlmostEqual(tinh_diem_trung_binh(10, 10), 10.0)
        self.assertAlmostEqual(tinh_diem_trung_binh(0, 5), 2.5)

    def test_tinh_diem_trung_binh_khong_hop_le(self):
        with self.assertRaises(ValueError):
            tinh_diem_trung_binh(-1.0, 8.0)
        with self.assertRaises(ValueError):
            tinh_diem_trung_binh(8.0, 10.5)

    def test_xep_loai_cac_muc(self):
        self.assertEqual(xep_loai(8.0), "Giỏi")
        self.assertEqual(xep_loai(9.2), "Giỏi")
        self.assertEqual(xep_loai(6.5), "Khá")
        self.assertEqual(xep_loai(7.9), "Khá")
        self.assertEqual(xep_loai(5.0), "Trung bình")
        self.assertEqual(xep_loai(6.4), "Trung bình")
        self.assertEqual(xep_loai(4.9), "Yếu")
        self.assertEqual(xep_loai(0.0), "Yếu")


if __name__ == "__main__":
    unittest.main()
