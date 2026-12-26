#game kertas, gunting batu
import random
print("Selamat datang di permainan Kertas, Gunting, Batu!")
tampilkan_menu = True
while tampilkan_menu:
    print("\nMenu:")
    print("1. Mainkan Permainan")
    print("2. Keluar")
    pilihan = input("Pilih opsi (1/2): ")
    if pilihan == '1':
        pilihan_user = input("Masukkan pilihan Anda (kertas/gunting/batu): ").lower()
        pilihan_computer = random.choice(['kertas', 'gunting', 'batu'])
        print(f"Pilihan komputer: {pilihan_computer}")
        if pilihan_user == pilihan_computer:
            print("Hasil: Seri!")
        elif(pilihan_user == 'kertas' and pilihan_computer == 'batu') or \
            (pilihan_user == 'gunting' and pilihan_computer == 'kertas') or \
            (pilihan_user == 'batu' and pilihan_computer == 'gunting'):  
            print("Hasil: Anda Menang!")
        elif pilihan_user in ['kertas', 'gunting', 'batu']:
            print("Hasil: Komputer Menang!")
        else:
            print("Pilihan tidak valid. Silakan pilih kertas, gunting, atau batu.")
    elif pilihan == '2':
        print("Terima kasih telah bermain! Sampai jumpa lagi.")
        tampilkan_menu = False
