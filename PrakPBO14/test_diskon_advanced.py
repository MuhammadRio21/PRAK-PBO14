# test_diskon_advanced.py
import unittest
from diskon_service import DiskonCalculator

class TestDiskonLanjut(unittest.TestCase):

    def setUp(self):
        self.calc = DiskonCalculator()

    def test_float_diskon(self):
        """Tes 5: Uji nilai float (misal: diskon 33% pada 999)."""
        # 999 * 33% = 329.67. Harga Akhir = 669.33
        hasil = self.calc.hitung_diskon(999, 33)

        # Gunakan assertAlmostEqual untuk float agar tidak error karena presisi koma
        # places=2 artinya cek sampai 2 angka di belakang koma
        self.assertAlmostEqual(hasil, 669.33, places=2)

    def test_harga_nol(self):
        """Tes 6: Uji Edge Case (harga awal 0)."""
        hasil = self.calc.hitung_diskon(0, 50)
        self.assertEqual(hasil, 0.0)

if __name__ == '__main__':
    unittest.main()