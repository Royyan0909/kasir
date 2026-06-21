import os

def cetak_header():
    print("|========================================|")
    print("|           PROGRAM MESIN KASIR          |")
    print("|                  R ZONE                |")
    print("|           JAWA BARAT, INDONESIA        |")
    print("|========================================|")

def tampilkan_menu():
    print("| :            PILIH MENU              : |")
    print("|========================================|")
    print("| 1. Mie Goreng            Rp 15.000     |")
    print("| 2. Jus                   Rp 10.000     |")
    print("| 3. Nasi Uduk             Rp 12.000     |")
    print("| 4. Nasi Goreng           Rp 18.000     |")
    print("| 5. Siomay Dimsum         Rp 20.000     |")
    print("|========================================|")

def kasir():
    total_bayar = 0
    list_pesanan = []
    
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        cetak_header()
        tampilkan_menu()
        
        pilihan = int(input(" PILIH MENU (1/2/3/4/5) : "))
        porsi = int(input(" Berapa Porsi            : "))
        
        if pilihan == 1:
            nama = "Mie Goreng"
            harga = 15000
        elif pilihan == 2:
            nama = "Jus"
            harga = 10000
        elif pilihan == 3:
            nama = "Nasi Uduk"
            harga = 12000
        elif pilihan == 4:
            nama = "Nasi Goreng"
            harga = 18000
        elif pilihan == 5:
            nama = "Siomay Dimsum"
            harga = 20000
        else:
            print(" Menu tidak tersedia!")
            continue

        subtotal = harga * porsi
        total_bayar += subtotal
        list_pesanan.append(f"{nama:15} x{porsi}  Rp {subtotal:,}")
        
        print(f" > {nama} ({porsi} porsi) : Rp {subtotal:,}")
        
        ulangi = input("\n Tambah menu lain? (y/n): ")
        if ulangi.lower() != 'y':
            break

    # Cetak Struk Akhir yang Rapih untuk di-Print
    print("\n\n")
    print("|========================================|")
    print("|               STRUK PEMBAYARAN         |")
    print("|                    R ZONE              |")
    print("|========================================|")
    for pesanan in list_pesanan:
        print(f"| {pesanan:<38} |")
    print("|----------------------------------------|")
    print(f"| TOTAL BAYAR : Rp {total_bayar:>21,.0f} |")
    print("|========================================|")
    print("|      TERIMA KASIH TELAH BERBELANJA     |")
    print("|========================================|")

if __name__ == "__main__":
    kasir()