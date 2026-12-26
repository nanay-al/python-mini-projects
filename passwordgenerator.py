import random

huruf = "abcdefghijklmnopqrstuvwxyz"
angka = "0123456789"
simbol = "!@#$%^&*()"

semua_karakter = huruf + huruf.upper() + angka + simbol

password = "".join(random.sample(semua_karakter, 12))

print("Generated Password: ", password)