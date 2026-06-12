"""
Program Daftar Tugas Karyawan Harian
Menampilkan nama karyawan dan tugas yang harus dikerjakan hari itu.
Mudah dimodifikasi - tinggal ubah data_tugas di bawah.
"""

import tkinter as tk
from tkinter import ttk, messagebox


# ====== DATA AWAL (bisa diganti / ditambah sesuai kebutuhan) ======
data_tugas = [
    {"id": 1, "nama": "Andi Saputra", "tugas": "Mengecek server dan backup data"},
    {"id": 2, "nama": "Budi Santoso", "tugas": "Rapat koordinasi tim & review laporan"},
    {"id": 3, "nama": "Citra Dewi", "tugas": "Input data administrasi dan arsip surat"},
]


# ====== FUNGSI-FUNGSI ======

def refresh_table():
    """Memuat ulang isi tabel dari data_tugas"""
    for row in tree.get_children():
        tree.delete(row)
    for item in data_tugas:
        tree.insert("", tk.END, values=(item["id"], item["nama"], item["tugas"]))


def tambah_data():
    """Menambah data tugas baru"""
    nama = entry_nama.get().strip()
    tugas = entry_tugas.get().strip()

    if not nama or not tugas:
        messagebox.showwarning("Peringatan", "Nama dan tugas harus diisi!")
        return

    new_id = max([item["id"] for item in data_tugas], default=0) + 1
    data_tugas.append({"id": new_id, "nama": nama, "tugas": tugas})

    refresh_table()
    clear_entries()


def hapus_data():
    """Menghapus data yang dipilih"""
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Peringatan", "Pilih data yang ingin dihapus!")
        return

    item = tree.item(selected[0])
    item_id = item["values"][0]

    data_tugas[:] = [d for d in data_tugas if d["id"] != item_id]
    refresh_table()


def edit_data():
    """Mengubah data yang dipilih dengan isian form saat ini"""
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Peringatan", "Pilih data yang ingin diedit!")
        return

    nama = entry_nama.get().strip()
    tugas = entry_tugas.get().strip()

    if not nama or not tugas:
        messagebox.showwarning("Peringatan", "Nama dan tugas harus diisi!")
        return

    item = tree.item(selected[0])
    item_id = item["values"][0]

    for d in data_tugas:
        if d["id"] == item_id:
            d["nama"] = nama
            d["tugas"] = tugas
            break

    refresh_table()
    clear_entries()


def on_select(event):
    """Saat baris tabel dipilih, isi form dengan data tersebut"""
    selected = tree.selection()
    if not selected:
        return
    item = tree.item(selected[0])
    values = item["values"]

    clear_entries()
    entry_nama.insert(0, values[1])
    entry_tugas.insert(0, values[2])


def clear_entries():
    entry_nama.delete(0, tk.END)
    entry_tugas.delete(0, tk.END)


# ====== TAMPILAN (GUI) ======

root = tk.Tk()
root.title("Daftar Tugas Karyawan Hari Ini")
root.geometry("600x420")
root.resizable(False, False)

# --- Judul ---
label_judul = tk.Label(root, text="DAFTAR TUGAS KARYAWAN HARI INI", font=("Arial", 14, "bold"))
label_judul.pack(pady=10)

# --- Frame Form Input ---
frame_form = tk.Frame(root)
frame_form.pack(pady=5)

tk.Label(frame_form, text="Nama:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
entry_nama = tk.Entry(frame_form, width=30)
entry_nama.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_form, text="Tugas:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
entry_tugas = tk.Entry(frame_form, width=50)
entry_tugas.grid(row=1, column=1, padx=5, pady=5)

# --- Frame Tombol ---
frame_btn = tk.Frame(root)
frame_btn.pack(pady=5)

btn_tambah = tk.Button(frame_btn, text="Tambah", width=12, command=tambah_data, bg="#4CAF50", fg="white")
btn_tambah.grid(row=0, column=0, padx=5)

btn_edit = tk.Button(frame_btn, text="Edit", width=12, command=edit_data, bg="#2196F3", fg="white")
btn_edit.grid(row=0, column=1, padx=5)

btn_hapus = tk.Button(frame_btn, text="Hapus", width=12, command=hapus_data, bg="#f44336", fg="white")
btn_hapus.grid(row=0, column=2, padx=5)

btn_clear = tk.Button(frame_btn, text="Bersihkan Form", width=14, command=clear_entries)
btn_clear.grid(row=0, column=3, padx=5)

# --- Tabel (Treeview) ---
columns = ("ID", "Nama", "Tugas")
tree = ttk.Treeview(root, columns=columns, show="headings", height=10)

tree.heading("ID", text="ID")
tree.heading("Nama", text="Nama")
tree.heading("Tugas", text="Tugas yang Harus Dikerjakan")

tree.column("ID", width=40, anchor="center")
tree.column("Nama", width=150)
tree.column("Tugas", width=380)

tree.pack(pady=10)
tree.bind("<<TreeviewSelect>>", on_select)

# --- Load data awal ---
refresh_table()

root.mainloop()