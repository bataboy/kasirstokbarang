# ==================================================
#  DATA AWAL BARANG
# ==================================================

DATA_AWAL = {
    "B001": {"nama": "Indomie", "harga": 3500, "stok": 50},
    "B002": {"nama": "Air Mineral", "harga": 4000, "stok": 30},
    "B003": {"nama": "Roti", "harga": 5000, "stok": 20},
    "B004": {"nama": "Susu", "harga": 8000, "stok": 15},
    "B005": {"nama": "Sabun", "harga": 6000, "stok": 25}
}

FILE_BARANG = "data_barang.txt"
FILE_TRANSAKSI = "riwayat_transaksi.txt"
FILE_STRUK = "struk_transaksi.txt"


# ==================================================
# MENYIMPAN DATA BARANG
# ==================================================

def simpan_barang(data_barang):
    """
    Menyimpan seluruh data barang ke file teks.

    Parameter:
        data_barang (dict): Data barang dan stok.

    Return:
        bool: True jika berhasil, False jika gagal.

    Prasyarat:
        Data barang berbentuk dictionary yang valid.
    """
    try:
        with open(FILE_BARANG, "w", encoding="utf-8") as file:
            for kode, barang in data_barang.items():
                file.write(
                    f"{kode}|{barang['nama']}|"
                    f"{barang['harga']}|{barang['stok']}\n"
                )
        return True

    except (OSError, KeyError, TypeError):
        print("Gagal menyimpan data barang.")
        return False


# ==================================================
#  MEMUAT DATA BARANG
# ==================================================

def muat_barang():
    """
    Membaca data barang dari file teks.

    Parameter:
        Tidak ada.

    Return:
        dict: Data barang yang berhasil dibaca.

    Prasyarat:
        File dapat dibaca jika sudah tersedia.
        Jika belum tersedia, data awal digunakan.
    """
    data_barang = {}

    if not os.path.exists(FILE_BARANG):
        data_barang = {
            kode: barang.copy()
            for kode, barang in DATA_AWAL.items()
        }
        simpan_barang(data_barang)
        return data_barang

    try:
        with open(FILE_BARANG, "r", encoding="utf-8") as file:
            for baris in file:
                bagian = baris.strip().split("|")

                if len(bagian) != 4:
                    continue

                kode, nama, harga, stok = bagian

                try:
                    harga = int(harga)
                    stok = int(stok)

                    if harga <= 0 or stok < 0:
                        continue

                    data_barang[kode] = {
                        "nama": nama,
                        "harga": harga,
                        "stok": stok
                    }

                except ValueError:
                    continue

    except OSError:
        print("File barang tidak dapat dibaca.")

    return data_barang


# ==================================================
#  MENAMPILKAN BARANG
# ==================================================

def tampilkan_barang(data_barang):
    """
    Menampilkan daftar barang yang tersedia.

    Parameter:
        data_barang (dict): Data barang toko.

    Return:
        None.

    Prasyarat:
        Data barang berbentuk dictionary.
    """
    print("\n========== DAFTAR BARANG ==========")

    if not data_barang:
        print("Belum ada barang tersedia.")
        return

    print(f"{'Kode':<8} {'Nama':<18} {'Harga':>12} {'Stok':>8}")
    print("-" * 50)

    for kode, barang in data_barang.items():
        print(
            f"{kode:<8} "
            f"{barang['nama']:<18} "
            f"Rp{barang['harga']:>10,} "
            f"{barang['stok']:>8}"
        )

    print("=" * 50)
