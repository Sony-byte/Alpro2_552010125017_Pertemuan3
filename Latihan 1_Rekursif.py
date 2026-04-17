# Latihan 1_Rekursif
# Sony Iman Kurnia
# 552010125017
# 11 - April - 2026

import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def faktorial_rekursif(n):
    # Challenge 1: validasi di dalam fungsi juga
    if n < 0:
        print("Error: n tidak boleh negatif")
        return None

    # base case
    if n == 0:
        print("faktorial(0) = 1")
        return 1
    
    # Challenge 2: trace recursion
    print(f"memanggil faktorial({n})")
    
    hasil = n * faktorial_rekursif(n - 1)
    
    print(f"kembali ke faktorial({n}) = {hasil}")
    return hasil


while True:
    clear_screen()

    print("====================================")
    print("     PROGRAM FAKTORIAL REKURSIF")
    print("====================================")
    print("Nama : Sony Iman Kurnia")
    print("NIM  : 52010125017")  
    print("====================================\n")

    try:
        n = int(input("Masukkan nilai n: "))

        # validasi awal (tetap dipakai)
        if n < 0:
            print("Input tidak boleh negatif!")
        else:
            print("\nProses Rekursi:")
            hasil = faktorial_rekursif(n)
            
            if hasil is not None:
                print("\nHasil (Rekursif):", hasil)

    except ValueError:
        print("Input harus berupa angka!")

    ulang = input("\nHitung lagi? (y/n): ").lower()
    if ulang != 'y':
        print("\nTerima kasih telah menggunakan program!")
        break