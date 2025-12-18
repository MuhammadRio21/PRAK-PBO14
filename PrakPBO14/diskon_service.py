# diskon_service.py
import pdb

# diskon_service.py (Versi BUGGY untuk Latihan D)
import pdb

class DiskonCalculator:
    def hitung_diskon(self, harga_awal: float, persentase_diskon: int) -> float:
       #pdb.set_trace() # Aktifkan breakpoint untuk tugas DEBUG_REPORT

        jumlah_diskon = harga_awal * (persentase_diskon / 100)
        harga_setelah_diskon = harga_awal - jumlah_diskon

        # BUG: Ceritanya programmer lupa menghapus kode tes PPN ini
        harga_akhir = harga_setelah_diskon * 1.1

        return harga_akhir

# --- UJI COBA (Ini adalah test case yang akan GAGAL) ---
if __name__ == '__main__':
    calc = DiskonCalculator()
    # Input: 1000 - 10%. Hasil yang diharapkan: 900.0
    hasil = calc.hitung_diskon(1000, 10)
    print(f"Hasil: {hasil}")
    # Output: Hasil -9000.0 (Salah)