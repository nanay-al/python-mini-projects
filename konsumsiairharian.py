# Import modul datetime untuk mengambil tanggal hari ini
import datetime

# Membuat dictionary kosong untuk menyimpan data konsumsi air
data_air = {}

# Perulangan utama agar program terus berjalan sampai user memilih keluar
while True:
    # Menampilkan menu utama
    print("\n=== Program Monitoring Konsumsi Air Harian ===")
    print("1. Input konsumsi air")
    print("2. Lihat laporan harian")
    print("3. Lihat total semua data")
    print("4. Keluar")

    # Meminta input pilihan dari user
    pilihan = input("Pilih menu (1-4): ")

    # Jika user memilih 1 → input data konsumsi air
    if pilihan == "1":
        # Ambil tanggal hari ini
        hari_ini = datetime.date.today()
        # Ubah format tanggal jadi teks, contoh: 2025-10-14
        tanggal = hari_ini.strftime("%Y-%m-%d")
        try:
            # Minta jumlah air yang digunakan dalam liter
            jumlah = float(input("Masukkan jumlah air (liter): "))
        except ValueError:
            # Jika user tidak memasukkan angka, tampilkan pesan error
            print("Input harus angka.")
            continue  # Kembali ke menu utama

        # Jika tanggal sudah ada di dictionary, tambahkan jumlahnya
        if tanggal in data_air:
            data_air[tanggal] += jumlah
        # Jika tanggal belum ada, buat data baru
        else:
            data_air[tanggal] = jumlah

        # Tampilkan pesan konfirmasi setelah data tersimpan
        print(f"Data tersimpan! Total air untuk {tanggal}: {data_air[tanggal]} liter")

    # Jika user memilih 2 → tampilkan laporan harian
    elif pilihan == "2":
        # Ambil tanggal hari ini dalam format teks
        hari_ini = datetime.date.today().strftime("%Y-%m-%d")
        # Cek apakah ada data untuk hari ini
        if hari_ini in data_air:
            # Jika ada, tampilkan jumlah konsumsi air hari ini
            print(f"Konsumsi air hari ini ({hari_ini}): {data_air[hari_ini]} liter")
        else:
            # Jika tidak ada, beri tahu user
            print("Belum ada data untuk hari ini.")

    # Jika user memilih 3 → tampilkan seluruh data yang tersimpan
    elif pilihan == "3":
        # Cek apakah dictionary kosong
        if not data_air:
            print("Belum ada data yang tersimpan.")
        else:
            print("\n=== Laporan Total Konsumsi Air ===")
            total = 0  # Variabel untuk menjumlahkan semua konsumsi
            # Tampilkan setiap data yang tersimpan
            for tgl, jumlah in data_air.items():
                print(f"{tgl}: {jumlah} liter")
                total += jumlah  # Tambahkan ke total
            # Tampilkan total keseluruhan
            print(f"Total seluruh konsumsi air: {total} liter")

    # Jika user memilih 4 → keluar dari program
    elif pilihan == "4":
        print("Terima kasih! Program selesai.")
        break  # Hentikan perulangan dan keluar dari program

    # Jika user memasukkan pilihan selain 1–4
    else:
        print("Pilihan tidak valid, coba lagi.")