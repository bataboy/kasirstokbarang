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
