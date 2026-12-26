tugas = []
def tampilkan_menu():
    print("=== APLIKASI TO-DO LIST ===")
    print("1. Tambah Tugas")
    print("2. Lihat Tugas")
    print("3. Hapus Tugas")
    print("4. Keluar")
def tambah_tugas():
    tugas_baru = input("Masukkan tugas baru: ")
    tugas.append(tugas_baru)
    print(f'Tugas "{tugas_baru}" telah ditambahkan.')
def lihat_tugas():
    if not tugas:
        print("Tidak ada tugas dalam daftar.")
    else:
        print("Daftar Tugas:")
        for i, t in enumerate(tugas, start=1):
            print(f"{i}. {t}")
def tandai_selesai():
    lihat_tugas()
    if tugas:
        try:
            nomor = int(input("Masukkan nomor tugas yang telah selesai: "))
            if 1 <= nomor <= len(tugas):
                tugas_selesai = tugas.pop(nomor - 1)
                print(f'Tugas "{tugas_selesai}" telah dihapus dari daftar.')
            else:
                print("Nomor tugas tidak valid.")
        except ValueError:
            print("Input tidak valid. Harap masukkan nomor tugas.")
def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-4): ")
        if pilihan == '1':
            tambah_tugas()
        elif pilihan == '2':
            lihat_tugas()
        elif pilihan == '3':
            tandai_selesai()
        elif pilihan == '4':
            print("Terima kasih telah menggunakan aplikasi To-Do List.")
            break
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")
