import sqlite3

# Koneksi ke database (file akan dibuat jika belum ada)
koneksikeDB = sqlite3.connect('cars.db')

# Cursor untuk menjalankan perintah SQL
k = koneksikeDB.cursor()

# Pastikan tabel TBCars sudah ada
k.execute("""
    CREATE TABLE IF NOT EXISTS TBCars (
        id    INTEGER PRIMARY KEY,
        brand TEXT,
        model TEXT,
        price INTEGER
    )
""")
koneksikeDB.commit()


# ========== FUNGSI CRUD ==========

def create_car():
    print("\n=== CREATE (tambah data mobil) ===")
    id_mobil   = int(input("Masukkan ID mobil        : "))
    brand      = input("Masukkan brand           : ")
    model      = input("Masukkan model           : ")
    price      = int(input("Masukkan harga (integer) : "))

    k.execute("""
        INSERT INTO TBCars (id, brand, model, price)
        VALUES (?, ?, ?, ?)
    """, (id_mobil, brand, model, price))

    koneksikeDB.commit()
    print(">> Data mobil berhasil ditambahkan.\n")


def read_cars():
    print("\n=== READ (tampil semua data mobil) ===")
    k.execute("SELECT id, brand, model, price FROM TBCars")
    rows = k.fetchall()

    if not rows:
        print("Belum ada data mobil.\n")
        return

    for r in rows:
        print(f"ID: {r[0]}, Brand: {r[1]}, Model: {r[2]}, Price: {r[3]}")
    print()  # baris kosong


def update_car():
    print("\n=== UPDATE (ubah data mobil) ===")
    id_mobil = int(input("Masukkan ID mobil yang akan diubah: "))

    # Cek apakah ID ada
    k.execute("SELECT id, brand, model, price FROM TBCars WHERE id = ?", (id_mobil,))
    row = k.fetchone()
    if row is None:
        print(">> ID tidak ditemukan.\n")
        return

    print(f"Data sekarang: ID={row[0]}, Brand={row[1]}, Model={row[2]}, Price={row[3]}")

    brand_baru = input("Brand baru  (kosongkan jika tidak diubah): ")
    model_baru = input("Model baru  (kosongkan jika tidak diubah): ")
    price_baru = input("Price baru  (kosongkan jika tidak diubah): ")

    # Jika input kosong, pakai nilai lama
    if brand_baru == "":
        brand_baru = row[1]
    if model_baru == "":
        model_baru = row[2]
    if price_baru == "":
        price_baru = row[3]
    else:
        price_baru = int(price_baru)

    k.execute("""
        UPDATE TBCars
        SET brand = ?, model = ?, price = ?
        WHERE id = ?
    """, (brand_baru, model_baru, price_baru, id_mobil))

    koneksikeDB.commit()
    print(">> Data mobil berhasil diupdate.\n")


def delete_car():
    print("\n=== DELETE (hapus data mobil) ===")
    id_mobil = int(input("Masukkan ID mobil yang akan dihapus: "))

    k.execute("DELETE FROM TBCars WHERE id = ?", (id_mobil,))
    if k.rowcount == 0:
        print(">> ID tidak ditemukan.\n")
    else:
        koneksikeDB.commit()
        print(">> Data mobil berhasil dihapus.\n")


# ========== MENU UTAMA ==========

def tampilkan_menu():
    print("===== MENU CRUD TBCars =====")
    print("1. Tambah data mobil   (CREATE)")
    print("2. Tampilkan semua mobil (READ)")
    print("3. Ubah data mobil     (UPDATE)")
    print("4. Hapus data mobil    (DELETE)")
    print("5. Keluar")
    print("============================")


if __name__ == "__main__":
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            create_car()
        elif pilihan == "2":
            read_cars()
        elif pilihan == "3":
            update_car()
        elif pilihan == "4":
            delete_car()
        elif pilihan == "5":
            print("Keluar dari program.")
            break
        else:
            print("Pilihan tidak dikenal, coba lagi.\n")

    # Tutup koneksi saat selesai
    koneksikeDB.close()
