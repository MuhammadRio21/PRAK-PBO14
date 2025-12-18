# diskon_service.py (Versi BUGGY untuk Latihan D)
import pdb

class DiskonCalculator:
    def hitung_diskon(self, harga_awal: float, persentase_diskon: int) -> float:
        pdb.set_trace() # Aktifkan breakpoint untuk tugas DEBUG_REPORT
        
        jumlah_diskon = harga_awal * (persentase_diskon / 100)
        harga_setelah_diskon = harga_awal - jumlah_diskon
        
        # BUG: Ceritanya programmer lupa menghapus kode tes PPN ini
        harga_akhir = harga_setelah_diskon * 1.1 
        
        return harga_akhir