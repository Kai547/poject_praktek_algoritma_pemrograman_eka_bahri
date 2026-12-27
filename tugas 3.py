def linear_search_string(data, target):
    target_bersih = target.strip().lower()
    for i in range(len(data)):
        if data[i].strip().lower() == target_bersih:
            return i
    return -1


def binary_search_string(data_urut, target):
    kiri = 0
    kanan = len(data_urut) - 1
    target_bersih = target.strip().lower()

    while kiri <= kanan:
        tengah = (kiri + kanan) // 2
        nilai_tengah = data_urut[tengah].strip().lower()

        if nilai_tengah == target_bersih:
            return tengah
        elif nilai_tengah < target_bersih:
            kiri = tengah + 1
        else:
            kanan = tengah - 1

    return -1



nama_terurut = sorted(  ["valdo",
        "Rafaelo",
        "Alex",
        "hanth",
        "Hank",
        "chris",
        "Leon",
        "Alice",
        "Lukas",
        "Jill",
        "Layla"],key=lambda s: s.strip().lower())
di_cari = input("masukkan nama  : ")


hasil= linear_search_string(nama_terurut,di_cari)
print("Linear:", hasil)

hasil2= binary_search_string(nama_terurut,di_cari)
print("Binary indeks ke:", hasil2, )