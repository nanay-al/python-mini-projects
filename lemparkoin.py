#game lempar koin (heads or tails game)
import random

def lempar_koin():
    pilihan = ['heads', 'tails']
    hasil = random.choice(pilihan)
    return hasil
if __name__ == "__main__":
    print("Selamat datang di permainan lempar koin!")
    tebakan = input("Tebak hasil lemparan koin (heads/tails): ").lower()
    hasil = lempar_koin()
    print(f"Hasil lemparan koin: {hasil}")
    if tebakan == hasil:
        print("Selamat! Tebakan Anda benar.")
    else:
        print("Maaf, tebakan Anda salah.")
print(f"Jawaban yang benar adalah: {hasil}")
print("Terima kasih telah bermain!")
