import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
frame = tk.Frame(root)
frame.pack()

root.title("Aplikasi prediksi Prodi Teknologi Informasi")
root.geometry("400x400")

judul_label = tk.Label(root, text = "Aplikasi prediksi Prodi Teknologi Informasi")
judul_label.grid()

labels =[]
entries=[]

for i in range(100):
    tk.Label(root, text ="Hasil nilai adalah: ")

def hasil_prediksi():
    try:
        # Loop untuk memeriksa setiap nilai mata pelajaran yang dimasukkan pengguna
        for i, entry in enumerate(entries):  # enumerate digunakan untuk mendapatkan index nilai
            nilai = int(entry.get())  # Mengambil nilai dari Entry dan mengonversinya menjadi integer
            # Memeriksa apakah nilai berada dalam rentang 0-100
            if not (0 <= nilai <= 100):
                # Jika tidak, maka ValueError akan dilemparkan dengan pesan kesalahan
                raise ValueError(f"Nilai Mata Pelajaran {i+1} harus berupa angka antara 0-100")
        
        # Jika semua nilai valid, tampilkan hasil prediksi program studi
        hasil_label.config(text="Prediksi Prodi: Teknologi Informasi")
    except ValueError as ve:
        # Menampilkan pesan kesalahan jika nilai yang dimasukkan tidak valid
        messagebox.showerror("Error", f"Kesalahan: {ve}")

HasilPrediksi_button = tk.button(root, text = "Berapa hasil prediksinya: ")
HasilPrediksi_button.pack()

hasil_label = tk.label(root, text = "Hasilnya adalah: ")
hasil_label.pack()
root.mainloop()