from utils import *
import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

while True:
    clear()
    print("=== MENU BANGUN RUANG ===")
    print("1. Kubus")
    print("2. Balok")
    print("3. Kerucut")
    print("4. Tabung")
    print("5. Bola")
    print("6. Limas Segiempat")
    print("7. Limas Segitiga")
    print("8. Limas Belah Ketupat")
    print("9. Limas Trapesium")
    print("10. Prisma Segitiga")
    print("11. Keluar")

    pilih = int(input("Pilih bangun ruang: "))
    clear()

    if pilih == 1:
        s = float(input("Masukkan sisi: "))
        v, l = kubus(s)
        print("Volume kubus:", v)
        print("Luas permukaan:", l)

    elif pilih == 2:
        p = float(input("Masukkan panjang: "))
        l = float(input("Masukkan lebar: "))
        t = float(input("Masukkan tinggi: "))
        v, lp = balok(p, l, t)
        print("Volume balok:", v)
        print("Luas permukaan:", lp)

    elif pilih == 3:
        r = float(input("Masukkan jari-jari: "))
        t = float(input("Masukkan tinggi: "))
        print("Volume kerucut:", kerucut(r, t))

    elif pilih == 4:
        r = float(input("Masukkan jari-jari: "))
        t = float(input("Masukkan tinggi: "))
        print("Volume tabung:", tabung(r, t))

    elif pilih == 5:
        r = float(input("Masukkan jari-jari: "))
        print("Volume bola:", bola(r))

    elif pilih == 6:
        s = float(input("Masukkan sisi alas: "))
        t = float(input("Masukkan tinggi: "))
        print("Volume limas segiempat:", limas_segiempat(s, t))

    elif pilih == 7:
        la = float(input("Masukkan luas alas: "))
        t = float(input("Masukkan tinggi: "))
        print("Volume limas segitiga:", limas_segitiga(la, t))

    elif pilih == 8:
        la = float(input("Masukkan luas alas: "))
        t = float(input("Masukkan tinggi: "))
        print("Volume limas belah ketupat:", limas_belahketupat(la, t))

    elif pilih == 9:
        la = float(input("Masukkan luas alas: "))
        t = float(input("Masukkan tinggi: "))
        print("Volume limas trapesium:", limas_trapesium(la, t))

    elif pilih == 10:
        la = float(input("Masukkan luas alas: "))
        t = float(input("Masukkan tinggi: "))
        print("Volume prisma segitiga:", prisma_segitiga(la, t))

    elif pilih == 11:
        break

    input()