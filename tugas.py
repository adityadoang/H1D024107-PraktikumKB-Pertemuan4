# PERCOBAAN 4
# Sistem Pakar Diagnosa Kerusakan Komputer dengan GUI Tkinter

import tkinter as tk
from tkinter import messagebox

# DATA KERUSAKAN & GEJALA
# Struktur: "Nama Kerusakan": ["Gejala1", "Gejala2", ...]
database_kerusakan = {
    "RAM Rusak": ["blue_screen", "restart_sendiri", "bunyi_beep"],
    "PSU Lemah": ["mati_mendadak", "tidak_menyala", "kipas_tidak_berputar"],
    "Overheat Prosesor": ["panas_berlebih", "restart_sendiri", "lambat"],
    "VGA Bermasalah": ["layar_blank", "artefak", "driver_crash"],
    "Hardisk Corrupt": ["loading_lama", "file_hilang", "suara_aneh"]
}

# DAFTAR SEMUA GEJALA UNTUK PERTANYAAN
semua_gejala = [
    ("blue_screen", "Apakah komputer mengalami blue screen?"),
    ("restart_sendiri", "Apakah komputer sering restart sendiri?"),
    ("bunyi_beep", "Apakah terdengar bunyi beep saat startup?"),
    ("mati_mendadak", "Apakah komputer sering mati mendadak?"),
    ("tidak_menyala", "Apakah komputer tidak bisa menyala?"),
    ("kipas_tidak_berputar", "Apakah kipas tidak berputar?"),
    ("panas_berlebih", "Apakah komputer terasa sangat panas?"),
    ("lambat", "Apakah komputer berjalan sangat lambat?"),
    ("layar_blank", "Apakah layar kosong/tidak tampil?"),
    ("artefak", "Apakah muncul garis/artefak di layar?"),
    ("driver_crash", "Apakah driver VGA sering crash?"),
    ("loading_lama", "Apakah loading sangat lama?"),
    ("file_hilang", "Apakah file sering hilang?"),
    ("suara_aneh", "Apakah hardisk mengeluarkan suara aneh?")
]

class AplikasiPakar:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar Diagnosa Kerusakan Komputer")
        self.gejala_terpilih = []
        self.index_pertanyaan = 0

        # Label Pertanyaan
        self.label_tanya = tk.Label(root, text="Selamat Datang di Sistem Pakar", font=("Arial", 12))
        self.label_tanya.pack(pady=20)

        # Tombol Mulai
        self.btn_mulai = tk.Button(root, text="Mulai Diagnosa", command=self.mulai_tanya)
        self.btn_mulai.pack(pady=10)

        # Frame Tombol Jawaban (disembunyikan di awal)
        self.frame_jawaban = tk.Frame(root)
        self.btn_ya = tk.Button(self.frame_jawaban, text="YA", width=10, command=lambda: self.jawab('y'))
        self.btn_tidak = tk.Button(self.frame_jawaban, text="TIDAK", width=10, command=lambda: self.jawab('t'))
        self.btn_ya.pack(side=tk.LEFT, padx=10)
        self.btn_tidak.pack(side=tk.LEFT, padx=10)

    def mulai_tanya(self):
        self.gejala_terpilih = []
        self.index_pertanyaan = 0
        self.btn_mulai.pack_forget()
        self.frame_jawaban.pack(pady=20)
        self.tampilkan_pertanyaan()

    def tampilkan_pertanyaan(self):
        if self.index_pertanyaan < len(semua_gejala):
            kode, teks = semua_gejala[self.index_pertanyaan]
            self.label_tanya.config(text=teks)
        else:
            self.proses_hasil()

    def jawab(self, respon):
        if respon == 'y':
            kode = semua_gejala[self.index_pertanyaan][0]
            self.gejala_terpilih.append(kode)
        self.index_pertanyaan += 1
        self.tampilkan_pertanyaan()

    def proses_hasil(self):
        hasil = []
        for kerusakan, syarat in database_kerusakan.items():
            if all(s in self.gejala_terpilih for s in syarat):
                hasil.append(kerusakan)

        kesimpulan = ", ".join(hasil) if hasil else "Tidak terdeteksi kerusakan"
        messagebox.showinfo("Hasil Diagnosa", f"Berdasarkan gejala Anda:\n\n{kesimpulan}")

        # reset ke awal
        self.frame_jawaban.pack_forget()
        self.btn_mulai.pack(pady=10)
        self.label_tanya.config(text="Diagnosa Selesai. Ingin mengulang?")

# Menjalankan Aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("400x250")
    app = AplikasiPakar(root)
    root.mainloop()