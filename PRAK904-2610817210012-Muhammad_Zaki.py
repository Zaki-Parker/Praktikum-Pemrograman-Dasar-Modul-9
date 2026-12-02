jumlahBarang = int(input())
stokBarang = {}

for i in range(jumlahBarang):
    barangStok = input().split()
    nama = barangStok[0]
    stok = barangStok[1]
    stokBarang[nama] = int(stok)

cekBarang = input()

for nama, stok in stokBarang.items():
    print(f"{nama} : {stok}")

if (cekBarang) in stokBarang:
    print(f"Stok {cekBarang} saat ini :", stokBarang[cekBarang])
else:
    print(f"Barang {cekBarang} tidak ada di gudang")