import time
import random
import os
from inputimeout import inputimeout, TimeoutOccurred

def bersihkan_layar():
    os.system("clear")

while True:

    print("=" * 25)
    print("       Quiz Player ML")
    print("=" * 25)
    time.sleep(0.5)

    nama = input("Masukan nicknamemu: ")
    level = int(input("Masukan Level akunmu: "))

    print("Selamat datang di Quiz ML")
    time.sleep(2)

    print("Berisi 10 soal")
    time.sleep(1)

    print("Loading... please wait for a second")
    time.sleep(2)

    for i in range(1, 11):
        print(f"Soal {i} -------> Status: Ready")
        time.sleep(0.2)

    print("Checking successfully done")
    time.sleep(2)

    print("Soal akan dimulai dalam...")

    for i in range(3, 0, -1):
        print(i)
        time.sleep(1)

    print("Mulai!\n")

    soal = [
        ("Hero apa yang berkaitan dengan awan?", "sora"),
        ("Hero apa yang khas dengan Epic?", "dyroth"),
        ("Untuk apa Oracle?", "memperkuat efek regen"),
        ("Tier rank tertinggi saat ini?", "immortal"),
        ("Bagaimana ulti old Bane?", "mengeluarkan kapal"),
        ("Retribution hanya untuk?", "hanya untuk jungler"),
        ("Jika musuh pilih Freya kita harus pick?", "minshittar"),
        ("Siapa hero ke 134?", "hirara"),
        ("Siapa rival montagenya Tigreal?", "atlas"),
        ("Berapa umur Mobile Legends?", "10")
    ]

    random.shuffle(soal)

    skor = 0

    for nomor, (pertanyaan, jawaban) in enumerate(soal, start=1):

        print(f"\nSoal {nomor}")
        print(pertanyaan)

        try:
            jawaban_user = inputimeout(
                prompt="Jawaban : ",
                timeout=10
            ).strip().lower()

        except TimeoutOccurred:
            print("\n⏰ Waktu habis!")
            jawaban_user = ""

        if jawaban_user == jawaban:
            print("✅ Benar")
            skor += 10
        else:
            print("❌ Salah")
            print("Jawaban yang benar :", jawaban)
            skor -= 5

        print("Skor :", skor)
        time.sleep(1)
        print("\n-------------------------------")
    print("===== Menunggu hasil =====")
    print("-------------------------------")
    time.sleep(3)

    print("\n===== HASIL QUIZ =====")
    print("Nickname :", nama)
    print("Level :", level)
    print("Skor Akhir :", skor)

    if skor >= 90:
        print("Rank : 🏆 Mythical Immortal")
    elif skor >= 80:
        print("Rank : 👑 Mythic Glory")
    elif skor >= 70:
        print("Rank : ⭐ Mythic")
    elif skor >= 60:
        print("Rank : 💎 Legend")
    elif skor >= 50:
        print("Rank : 💜 Epic")
    elif skor >= 40:
        print("Rank : 🛡️ Grandmaster")
    elif skor >= 30:
        print("Rank : 🥈 Master")
    elif skor >= 20:
        print("Rank : 🥉 Elite")
    else:
        print("Rank : ⚔️ Warrior")
      
print("\n=========================")
    ulang = input("Main lagi? (y/n): ").strip().lower()

    if ulang == "y":
        bersihkan_layar()
        continue
    elif ulang == "n":
        print("Terima kasih sudah bermain Quiz Player ML! 👋")
        break
    else:
        print("Masukkan hanya y atau n!")