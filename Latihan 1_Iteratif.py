# Latihan 1_Iteratif
# Sony Iman Kurnia
# 552010125017
# 11 - April - 2026

import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def faktorial_iteratif(n):
    # validasi
    if n < 0:
        print("Error: n tidak boleh negatif")
        return None

    hasil = 1
    
    print("\nProses Iterasi:")
    
    # trace proses
    for i in range(1, n + 1):
        print(f"langkah {i}: {hasil} x {i} = {hasil * i}")
        hasil *= i
    
    return hasil


while True:
    clear_screen()

    print("====================================")
    print("     PROGRAM FAKTORIAL ITERATIF")
    print("====================================")
    print("Nama : Sony Iman Kurnia")
    print("NIM  : 52010125017")  
    print("====================================\n")

    try:
        n = int(input("Masukkan nilai n: "))

        if n < 0:
            print("Input tidak boleh negatif!")
        else:
            hasil = faktorial_iteratif(n)
            
            if hasil is not None:
                print("\nHasil (Iteratif):", hasil)

    except ValueError:
        print("Input harus berupa angka!")

    ulang = input("\nHitung lagi? (y/n): ").lower()
    if ulang != 'y':
        print("\nTerima kasih telah menggunakan program!")
        break