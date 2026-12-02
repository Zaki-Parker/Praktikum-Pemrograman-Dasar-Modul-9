jumlahKota = int(input())
daftarKota = []
for i in range(jumlahKota):
    dataKota = input().split()
    nama = dataKota[0]
    lintang = float(dataKota[1])
    bujur = float(dataKota[2])
    koordinat = (nama, lintang, bujur)
    daftarKota.append(koordinat)

for nama, lintang, bujur in daftarKota:
    print(f"{nama}: lintang {lintang}, bujur {bujur}")

print(daftarKota[0])