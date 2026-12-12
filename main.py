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

# ==================================================
#  MENAMBAH BARANG ATAU STOK
# ==================================================

def tambah_barang(data_barang):
    """
    Menambahkan barang baru atau menambah stok barang lama.

    Parameter:
        data_barang (dict): Data barang toko.

    Return:
        bool: True jika berhasil, False jika gagal.

    Prasyarat:
        Kode barang tidak boleh kosong.
        Harga harus lebih dari nol.
        Jumlah stok tidak boleh negatif.
    """
    print("\n========== TAMBAH BARANG ==========")

    kode = input("Masukkan kode barang: ").strip().upper()

    if not kode or "|" in kode:
        print("Kode barang tidak valid.")
        return False

    if kode in data_barang:
        print("Barang sudah tersedia.")
        print("Nama barang:", data_barang[kode]["nama"])

        jumlah = input("Masukkan tambahan stok: ").strip()

        if not jumlah.isdigit() or int(jumlah) <= 0:
            print("Jumlah stok harus berupa angka positif.")
            return False

        data_barang[kode]["stok"] += int(jumlah)

    else:
        nama = input("Masukkan nama barang: ").strip()

        if not nama or "|" in nama:
            print("Nama barang tidak valid.")
            return False

        harga_input = input("Masukkan harga barang: ").strip()
        stok_input = input("Masukkan jumlah stok: ").strip()

        if not harga_input.isdigit() or not stok_input.isdigit():
            print("Harga dan stok harus berupa angka.")
            return False

        harga = int(harga_input)
        stok = int(stok_input)

        if harga <= 0 or stok <= 0:
            print("Harga dan stok harus lebih dari nol.")
            return False

        data_barang[kode] = {
            "nama": nama,
            "harga": harga,
            "stok": stok
        }

    if simpan_barang(data_barang):
        print("Barang berhasil ditambahkan atau diperbarui.")
        return True

    return False


# ==================================================
#  MENGHITUNG DISKON
# ==================================================

def hitung_diskon(total):
    """
    Menghitung diskon berdasarkan total belanja.

    Parameter:
        total (int): Total belanja sebelum diskon.

    Return:
        int: Jumlah potongan harga.

    Prasyarat:
        Total belanja harus berupa angka nonnegatif.
    """
    if not isinstance(total, int) or total < 0:
        raise ValueError("Total belanja tidak valid.")

    if total >= 100000:
        diskon = total * 10 // 100

    elif total >= 50000:
        diskon = total * 5 // 100

    else:
        diskon = 0

    return diskon


# ==================================================
#  MEMBUAT STRUK
# ==================================================

def buat_struk(transaksi):
    """
    Membuat teks struk berdasarkan data transaksi.

    Parameter:
        transaksi (dict): Informasi pembelian pelanggan.

    Return:
        str: Isi struk pembelian.

    Prasyarat:
        Transaksi memiliki daftar barang, subtotal,
        diskon, dan total pembayaran.
    """
    garis = "=" * 45

    struk = [
        garis,
        "             TOKO MAJU JAYA",
        "              STRUK BELANJA",
        garis,
        f"No. Transaksi : {transaksi['nomor']}",
        f"Tanggal       : {transaksi['tanggal']}",
        garis,
        "Daftar Pembelian:"
    ]

    for barang in transaksi["barang"]:
        struk.append(
            f"{barang['nama']} x{barang['jumlah']}"
        )
        struk.append(
            f"  Rp{barang['subtotal']:,}"
        )

    struk.extend([
        garis,
        f"Subtotal      : Rp{transaksi['subtotal']:,}",
        f"Diskon        : Rp{transaksi['diskon']:,}",
        garis,
        f"TOTAL BAYAR   : Rp{transaksi['total']:,}",
        garis,
        "       Terima kasih telah berbelanja!",
        garis
    ])

    return "\n".join(struk)

