#Program Perngakum Teks Sederhana
print("=== Program Perangkum Teks Sederhana ===")
def ringkas_teks(teks, jumlah_kalimat): # Fungsi untuk merangkum teks
    kalimat = teks.split('. ') # Memisahkan teks menjadi kalimat
    if jumlah_kalimat > len(kalimat): # Cek jika jumlah kalimat yang diminta lebih dari yang ada
        jumlah_kalimat = len(kalimat) # Batasi jumlah kalimat
    ringkasan = '. '.join(kalimat[:jumlah_kalimat]) # Gabungkan kalimat untuk ringkasan
    return ringkasan + ('.' if ringkasan else '') # Tambahkan titik di akhir jika ada ringkasan
teks_input = input("Masukkan teks yang ingin diringkas: ") # Input teks dari pengguna
jumlah_kalimat = int(input("Masukkan jumlah kalimat untuk ringkasan: ")) # Input jumlah kalimat untuk ringkasan
ringkasan = ringkas_teks(teks_input, jumlah_kalimat) # Panggil fungsi ringkas_teks
print("\nRingkasan:") # Tampilkan ringkasan
print(ringkasan) # Output ringkasan