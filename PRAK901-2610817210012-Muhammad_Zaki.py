barangBelanja = input().split(", ")
barangBaru = input()
barangBelanja.append(barangBaru)
barangDibeli = input()

if barangDibeli in barangBelanja:
    barangBelanja.remove(barangDibeli)
else:
    print(f"{barangDibeli} tidak ada di daftar")

print("Daftar belanja", barangBelanja)
print("Jumlah barang: ", len(barangBelanja))