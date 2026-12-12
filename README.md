
# ==================================
# PROGRAM REKAP NILAI KELAS
# ==================================

# Menyimpan data siswa
data_siswa = []

# Memasukkan jumlah siswa
jumlah = int(input("Masukkan jumlah siswa: "))

# Input data siswa
for i in range(jumlah):
    print("\nData siswa ke-", i + 1)

    nama = input("Nama siswa: ")

    tugas = float(input("Nilai tugas: "))
    uts = float(input("Nilai UTS: "))
    uas = float(input("Nilai UAS: "))

    # Menghitung rata-rata
    rata_rata = (tugas + uts + uas) / 3

    # Menentukan grade
    if rata_rata >= 85:
        grade = "A"
    elif rata_rata >= 75:
        grade = "B"
    elif rata_rata >= 65:
        grade = "C"
    else:
        grade = "D"

    # Menentukan kelulusan
    if rata_rata >= 75:
        status = "LULUS"
    else:
        status = "TIDAK LULUS"

    # Menyimpan data ke dalam list
    siswa = {
        "nama": nama,
        "rata_rata": rata_rata,
        "grade": grade,
        "status": status
    }

    data_siswa.append(siswa)


# Mengurutkan siswa berdasarkan nilai tertinggi
data_siswa.sort(
    key=lambda x: x["rata_rata"],
    reverse=True
)


# Menampilkan hasil rekap
print("\n==============================================")
print("             REKAP NILAI KELAS")
print("==============================================")

print("Ranking | Nama | Rata-rata | Grade | Status")
print("----------------------------------------------")

for i, siswa in enumerate(data_siswa):
    print(
        i + 1, "|",
        siswa["nama"], "|",
        round(siswa["rata_rata"], 2), "|",
        siswa["grade"], "|",
        siswa["status"]
    )

# Menghitung jumlah siswa lulus dan tidak lulus
lulus = 0
tidak_lulus = 0

for siswa in data_siswa:
    if siswa["status"] == "LULUS":
        lulus += 1
    else:
        tidak_lulus += 1

print("----------------------------------------------")
print("Jumlah siswa:", jumlah)
print("Jumlah lulus:", lulus)
print("Jumlah tidak lulus:", tidak_lulus)

print("==============================================")
print("       REKAP NILAI SELESAI")
print("==============================================")

# ==================================
# PROGRAM REKAP NILAI KELAS
# ==================================

# Menyimpan data siswa
data_siswa = []

# Memasukkan jumlah siswa
jumlah = int(input("Masukkan jumlah siswa: "))

# Input data siswa
for i in range(jumlah):
    print("\nData siswa ke-", i + 1)

    nama = input("Nama siswa: ")

    tugas = float(input("Nilai tugas: "))
    uts = float(input("Nilai UTS: "))
    uas = float(input("Nilai UAS: "))

    # Menghitung rata-rata
    rata_rata = (tugas + uts + uas) / 3

    # Menentukan grade
    if rata_rata >= 85:
        grade = "A"
    elif rata_rata >= 75:
        grade = "B"
    elif rata_rata >= 65:
        grade = "C"
    else:
        grade = "D"

    # Menentukan kelulusan
    if rata_rata >= 75:
        status = "LULUS"
    else:
        status = "TIDAK LULUS"

    # Menyimpan data ke dalam list
    siswa = {
        "nama": nama,
        "rata_rata": rata_rata,
        "grade": grade,
        "status": status
    }

    data_siswa.append(siswa)


# Mengurutkan siswa berdasarkan nilai tertinggi
data_siswa.sort(
    key=lambda x: x["rata_rata"],
    reverse=True
)


# Menampilkan hasil rekap
print("\n==============================================")
print("             REKAP NILAI KELAS")
print("==============================================")

print("Ranking | Nama | Rata-rata | Grade | Status")
print("----------------------------------------------")

for i, siswa in enumerate(data_siswa):
    print(
        i + 1, "|",
        siswa["nama"], "|",
        round(siswa["rata_rata"], 2), "|",
        siswa["grade"], "|",
        siswa["status"]
    )

# Menghitung jumlah siswa lulus dan tidak lulus
lulus = 0
tidak_lulus = 0

for siswa in data_siswa:
    if siswa["status"] == "LULUS":
        lulus += 1
    else:
        tidak_lulus += 1

print("----------------------------------------------")
print("Jumlah siswa:", jumlah)
print("Jumlah lulus:", lulus)
print("Jumlah tidak lulus:", tidak_lulus)

print("==============================================")
print("       REKAP NILAI SELESAI")
print("==============================================")
