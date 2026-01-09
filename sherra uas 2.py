# Fungsi untuk mencetak pola bintang segitiga
def cetak_pola(baris):
    for i in range(1, baris + 1):
        for j in range(i):
            print("*", end="")
        print()

# Program utama
jumlah_baris = int(input("Masukkan jumlah baris: "))
cetak_pola(jumlah_baris)