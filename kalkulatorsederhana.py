#kalkulator sederhana
bilangan1 = float(input("Masukkan bilangan pertama: "))
bilangan2 = float(input("Masukkan bilangan kedua: "))
print("Pilih operasi matematika:")
print("1. Penjumlahan (+)")
print("2. Pengurangan (-)")
print("3. Perkalian (*)")
print("4. Pembagian (/)")
operasi = input("Masukkan pilihan operasi (1/2/3/4): ")
if operasi == "1":
    hasil = bilangan1 + bilangan2
    print(f"Hasil: {bilangan1} + {bilangan2} = {hasil}")
elif operasi == "2":
    hasil = bilangan1 - bilangan2
    print(f"Hasil: {bilangan1} - {bilangan2} = {hasil}")
elif operasi == "3":
    hasil = bilangan1 * bilangan2
    print(f"Hasil: {bilangan1} * {bilangan2} = {hasil}")
elif operasi == "4":
    if bilangan2 != 0:
        hasil = bilangan1 / bilangan2
        print(f"Hasil: {bilangan1} / {bilangan2} = {hasil}")
    else:
        print("Error: Pembagian dengan nol tidak diperbolehkan.")
else:
    print("Error: Pilihan operasi tidak valid.")