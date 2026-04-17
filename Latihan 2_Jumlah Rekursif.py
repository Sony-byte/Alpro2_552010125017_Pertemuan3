# Latihan 2_Jumlah Rekursif
# Sony Iman Kurnia
# 552010125017
# 11 - April - 2026

import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def jumlah_rekursif(n):
    # validasi
    if n < 0:
        print("Error: n tidak boleh negatif")
        return None

    # base case
    if n == 1:
        print("jumlah_rekursif(1) = 1")
        return 1
    
    # trace recursion
    print(f"memanggil jumlah_rekursif({n})")
    
    hasil = n + jumlah_rekursif(n - 1)
    
    print(f"kembali ke jumlah_rekursif({n}) = {hasil}")
    return hasil


while True:
    clear_screen()

    print("====================================")
    print("      PROGRAM JUMLAH REKURSIF")
    print("====================================")
    print("Nama : Sony Iman Kurnia")
    print("NIM  : 52010125017")  
    print("====================================\n")

    try:
        n = int(input("Masukkan nilai n: "))

        if n < 0:
            print("Input tidak boleh negatif!")
        else:
            print("\nProses Rekursi:")
            hasil = jumlah_rekursif(n)
            
            if hasil is not None:
                print("\nJumlah:", hasil)

    except ValueError:
        print("Input harus berupa angka!")

    ulang = input("\nHitung lagi? (y/n): ").lower()
    if ulang != 'y':
        print("\nTerima kasih telah menggunakan program!")
        break