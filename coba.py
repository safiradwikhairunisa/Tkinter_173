import tkinter as tk
from tkinter import messagebox

root = tk.Tk
frame = tk.Frame(root)
frame.pack()
root.title("Hasil Prediksinya adalah: ")
root.geometry("10x10")

judul_label = tk.Label(root, text = "Aplikasi prediksi Prodi Teknologi Informasi")
judul_label.grid()
