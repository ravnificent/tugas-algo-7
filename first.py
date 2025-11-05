# -*- coding: utf-8 -*-
"""
Created on Wed Nov  5 11:30:43 2025

@author: razqyv
"""

def ubah_ke_ordinal(angka):
    # Menentukan akhiran berdasarkan aturan bahasa Inggris
    if 10 <= angka % 100 <= 20:  # Untuk kasus khusus seperti 11th, 12th, 13th
        akhiran = "th"
    else:
        # Menentukan akhiran berdasarkan digit terakhir
        if angka % 10 == 1:
            akhiran = "st"
        elif angka % 10 == 2:
            akhiran = "nd"
        elif angka % 10 == 3:
            akhiran = "rd"
        else:
            akhiran = "th"
    
    # Mengembalikan hasil gabungan angka dan akhiran
    return f"{angka}{akhiran}"

# Program utama
while True:
    try:
        angka = int(input(">>"))  # Input dari pengguna
        print(f">>{ubah_ke_ordinal(angka)}")  # Output hasil
    except ValueError:
        print("Masukkan angka yang valid!")