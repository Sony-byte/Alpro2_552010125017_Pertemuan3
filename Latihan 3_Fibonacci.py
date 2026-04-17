# Latihan 3_Fibonacci
# Sony Iman Kurnia
# 552010125017
# 11 - April - 2026

import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def fibonacci(n):
    # validasi
    if n < 0:
        print("Error: n tidak boleh negatif")
        return None

    # base case
    if n <= 1:
        print(f"fibonacci({n}) = {n}")
        return n

    # trace recursion
    print(f"memanggil fibonacci({n})")

    hasil = fibonacci(n - 1) + fibonacci(n - 2)

    print(f"kembali ke fibonacci({n}) = {hasil}")
    return hasil


while True:
    clear_screen()

    print("====================================")
    print("        PROGRAM FIBONACCI")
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
            hasil = fibonacci(n)

            if hasil is not None:
                print("\nFibonacci:", hasil)

    except ValueError:
        print("Input harus berupa angka!")

    ulang = input("\nHitung lagi? (y/n): ").lower()
    if ulang != 'y':
        print("\nTerima kasih telah menggunakan program!")
        break