print("\nPROGRAM INVENTARIS BARANG BERBASIS CRUD (CREATE, READ, UPDATE, DELETE)")

inventaris = {}

def tampilkan_semua():
    print("\nTAMPILKAN SEMUA BARANG")
    if len(inventaris) == 0:
        print("\nBelum ada data barang yang tersimpan. Silakan tambah barang terlebih dahulu pada menu ke - 4.")
        return
    
    header = ["ID Barang", "Nama Barang", "Harga (Rp)", "Stok", "Kategori"]
    data_tabel = []
    for id_barang, info in inventaris.items():
        data_tabel.append([
            id_barang,
            info[0],
            str(info[1]),
            str(info[2]),
            info[3]
        ])

    kolom_lebar = []
    for kol in range(len(header)):
        lebar_judul = len(header[kol])
        lebar_data = max(len(baris[kol]) for baris in data_tabel)
        kolom_lebar.append(max(lebar_judul, lebar_data))

    garis = "+"
    for lebar in kolom_lebar:
        garis = garis + "-" * (lebar + 2) + "+"
    
    print()
    print(garis)
    baris_header = "|"
    for i in range(len(header)):
        baris_header = baris_header + " " + header[i].ljust(kolom_lebar[i]) + " |"
    print(baris_header)
    print(garis)

    for baris in data_tabel:
        baris_tabel = "|"
        for i in range(len(baris)):
            baris_tabel = baris_tabel + " " + baris[i].ljust(kolom_lebar[i]) + " |"
        print(baris_tabel)
    print(garis)
    print()

    print("DAFTAR BARANG BERDASARKAN KATEGORI\n")
    kategori_unik = []
    for data in inventaris.values():
        if data[3] not in kategori_unik:
            kategori_unik.append(data[3])
    for kategori in kategori_unik:
        print("Kategori:", kategori)
        for id_barang, info in inventaris.items():
            if info[3] == kategori:
                print("-", info[0])
        print()

def cari_barang():
    print("\nCARI BARANG BERDASARKAN ID")
    while True:
        if len(inventaris) == 0:
            print("\nBelum ada data barang yang dapat dicari. Silakan tambah barang terlebih dahulu pada menu ke - 4.")
            return
        id_cari = input("Masukkan ID barang: ")
        if id_cari == "":
            print("Input tidak valid! ID tidak boleh kosong. Silakan ulangi.\n")
            continue
        if id_cari.isdigit() == False:
            print("Input tidak valid! ID hanya boleh berisi angka positif. Silakan ulangi.\n")
            continue
        if id_cari not in inventaris:
            print("Barang tidak ditemukan. Silakan masukkan ID yang sesuai.\n")
            continue
        print()
        print("Barang ditemukan!")
        print("Identitas Barang pada ID ke -", id_cari, "yaitu:")
        print("Nama Barang:", inventaris[id_cari][0])
        print("Harga: Rp", inventaris[id_cari][1])
        print("Stok:", inventaris[id_cari][2], "pcs")
        print("Kategori:", inventaris[id_cari][3])
        print()
        
        while True:
            cari_lagi = input("Apakah masih ada barang yang ingin Anda cari? (Y/T): ").upper()
            if cari_lagi == "Y":
                return cari_barang()
            elif cari_lagi == "T":
                return
            else:
                print("Input tidak valid! Masukkan 'Y' untuk Ya atau 'T' untuk Tidak. Silakan ulangi.\n")
    
def cari_kategori():
    print("\nCARI BARANG BERDASARKAN KATEGORI")
    while True:
        if len(inventaris) == 0:
            print("\nBelum ada data barang yang dapat dicari. Silakan tambah barang terlebih dahulu pada menu ke - 4.")
            return
        kategori_cari = input("Masukkan kategori barang yang ingin dicari (atk, kebersihan, elektronik, makanan / minuman, lainnya): ").lower()
        if kategori_cari == "":
            print("Input tidak valid! Kategori tidak boleh kosong.\n")
            continue
        if kategori_cari.replace(" ", "").isalpha() == False:
            print("Input tidak valid! Kategori hanya boleh berisi huruf.\n")
            continue

        kategori_unik = set()
        for data in inventaris.values():
            kategori_unik.add(data[3].lower())

        kamus_kategori = {
            "atk": "atk",
            "kebersihan": "kebersihan",
            "elektronik": "elektronik",
            "lainnya": "lainnya",
            "makanan": "makanan atau minuman",
            "minuman": "makanan atau minuman",
            "makanan atau minuman": "makanan atau minuman"
        }

        if kategori_cari not in kamus_kategori:
            print("\nKategori tidak tersedia dalam sistem. Silakan masukkan kategori yang sesuai (atk, kebersihan, elektronik, makanan / minuman, lainnya).\n")
            continue

        kategori_asli = kamus_kategori[kategori_cari]

        data_tabel = []
        for id_barang, data in inventaris.items():
            for kategori in kategori_unik:
                if data[3].lower() == kategori and kategori == kategori_asli:
                    data_tabel.append([
                        id_barang,
                        data[0],
                        str(data[1]),
                        str(data[2]),
                        data[3]
                    ])

        if len(data_tabel) == 0:
            print("\nTidak ditemukan barang dengan kategori tersebut. Silakan tambahkan barang dengan kategori tersebut terlebih dahulu pada menu ke - 4.")
            break

        header = ["ID Barang", "Nama Barang", "Harga (Rp)", "Stok", "Kategori"]

        kolom_lebar = []
        for kol in range(len(header)):
            lebar_judul = len(header[kol])
            lebar_data = max(len(baris[kol]) for baris in data_tabel)
            kolom_lebar.append(max(lebar_judul, lebar_data))

        garis = "+"
        for lebar in kolom_lebar:
            garis = garis + "-" * (lebar + 2) + "+"

        print("\nBarang dengan kategori:", kategori_asli)
        print(garis)
        baris_header = "|"
        for i in range(len(header)):
            baris_header = baris_header + " " + header[i].ljust(kolom_lebar[i]) + " |"
        print(baris_header)
        print(garis)

        for baris in data_tabel:
            baris_tabel = "|"
            for i in range(len(baris)):
                baris_tabel = baris_tabel + " " + baris[i].ljust(kolom_lebar[i]) + " |"
            print(baris_tabel)
        print(garis)
        print()
        
        while True:
            cari_lagi = input("Apakah masih ingin mencari kategori lain? (Y/T): ").upper()
            if cari_lagi == "Y":
                return cari_kategori()
            elif cari_lagi == "T":
                return
            else:
                print("Input tidak valid! Masukkan 'Y' atau 'T'.\n")

def tambah_barang():
    print("\nTAMBAH BARANG BARU")
    id_baru = str(len(inventaris) + 1)

    kategori_tuple = (
        "ATK",
        "Makanan atau Minuman",
        "Kebersihan",
        "Elektronik",
        "Lainnya"
    )

    while True:
        nama_baru = input("Masukkan nama barang baru: ")
        if nama_baru == "":
            print("Input tidak valid! Nama barang tidak boleh kosong. Silakan ulangi.\n")
            continue
        if nama_baru.replace(" ", "").isalnum() == False:
            print("Input tidak valid! Nama barang hanya boleh berisi huruf, angka, dan spasi. Silakan ulangi.\n")
            continue
        nama_sudah_ada = False
        for data in inventaris.values():
            if data[0].lower() == nama_baru.lower():
                nama_sudah_ada = True
                break
        if nama_sudah_ada:
            print("Nama barang sudah terdaftar! Gunakan nama barang yang lain.\n")
            continue
        break

    while True:
        harga_baru = input("Masukkan harga barang: ")
        try:
            harga_baru = int(harga_baru)
            if harga_baru < 250:
                print("Input tidak valid! Harga tidak boleh kurang dari 250 rupiah. Silakan ulangi.\n")
                continue
            if harga_baru > 6000000:
                print("Input tidak valid! Harga tidak boleh lebih dari 6.000.000 rupiah. Silakan ulangi.\n")
                continue
            break
        except:
            print("Input tidak valid! Harga hanya boleh berupa angka. Silakan ulangi.\n")

    while True:
        stok_baru = input("Masukkan stok awal barang: ")
        try:
            stok_baru = int(stok_baru)
            if stok_baru < 0:
                print("Input tidak valid! Stok tidak boleh bernilai negatif. Silakan ulangi.\n")
                continue
            break
        except:
            print("Input tidak valid! Stok hanya boleh berupa angka. Silakan ulangi.\n")

    while True:
        print("\nPilih kategori barang:")
        print("1.", kategori_tuple[0])
        print("2.", kategori_tuple[1])
        print("3.", kategori_tuple[2])
        print("4.", kategori_tuple[3])
        print("5.", kategori_tuple[4])
        kategori_input = input("Masukkan pilihan kategori (1-5): ")
        if kategori_input.isdigit() == False:
            print("Input tidak valid! Pilihan hanya boleh berupa angka.")
            continue
        kategori_input = int(kategori_input)
        if kategori_input < 1 or kategori_input > 5:
            print("Input tidak valid! Pilih kategori dari 1 sampai 5.")
            continue
        kategori_baru = kategori_tuple[kategori_input - 1]
        break

    inventaris[id_baru] = [nama_baru, harga_baru, stok_baru, kategori_baru]
    print("Barang berhasil ditambahkan!\n")

    while True:
        tambah_lagi = input("Apakah Anda ingin menambahkan barang lagi? (Y/T): ").upper()
        if tambah_lagi == "Y":
            return tambah_barang()
        elif tambah_lagi == "T":
            return
        else:
            print("Input tidak valid! Masukkan 'Y' atau 'T'. Silakan ulangi.\n")

def perbarui_stok():
    print("\nPERBARUI STOK BARANG")
    while True:
        if len(inventaris) == 0:
            print("\nBelum ada data barang yang dapat diperbarui. Silakan tambah barang terlebih dahulu pada menu ke - 4.")
            return
        id_update = input("Masukkan ID barang yang ingin diperbarui stoknya: ")
        if id_update == "":
            print("Input tidak valid! ID tidak boleh kosong. Silakan ulangi.\n")
            continue
        if id_update.isdigit() == False:
            print("Input tidak valid! ID hanya boleh berisi angka positif. Silakan ulangi.\n")
            continue
        if id_update not in inventaris:
            print("Barang tidak ditemukan. Silakan masukkan ID yang sesuai.\n")
            continue
        break

    print("\nSTOK BARANG SEMENTARA")
    print("ID Barang   :", id_update)
    print("Nama Barang :", inventaris[id_update][0])
    print("Harga       : Rp", inventaris[id_update][1])
    print("Stok        :", inventaris[id_update][2], "pcs")
    print("Kategori    :", inventaris[id_update][3])
    print()
    print("Silakan masukkan pilihan di bawah ini, stok barang bertambah atau berkurang.")
    print("1. Menambah stok")
    print("2. Mengurangi stok")

    while True:
        pilihan_stok = input("Masukkan pilihan (hanya di nomor 1 atau 2): ")
        if pilihan_stok.isdigit() == False:
            print("Input tidak valid! Pilihan hanya boleh berupa angka. \n")
            continue

        pilihan_stok = int(pilihan_stok)
        if pilihan_stok not in (1, 2):
            print("Input tidak valid! Pilih hanya di nomor 1 atau 2.\n")
            continue
        break

    if pilihan_stok == 1:
        while True:
            stok_tambah = input("Masukkan berapa stok yang ingin ditambah: ")
            if stok_tambah.isdigit() == False:
                print("Input tidak valid! Stok hanya boleh berupa angka.\n")
                continue
            stok_tambah = int(stok_tambah)
            if stok_tambah == 0:
                print("Input tidak valid! Perubahan stok tidak boleh bernilai 0.\n")
                continue
            inventaris[id_update][2] = inventaris[id_update][2] + stok_tambah
            print("\nSTOK BERHASIL DITAMBAH!")
            print("STOK BARANG SEKARANG")
            print("ID Barang  :", id_update)
            print("Nama       :", inventaris[id_update][0])
            print("Harga      : Rp", inventaris[id_update][1])
            print("Stok       :", inventaris[id_update][2], "pcs")
            print("Kategori   :", inventaris[id_update][3])
            print()
            break

    elif pilihan_stok == 2:
        stok_sekarang = inventaris[id_update][2]
        if stok_sekarang == 0:
                print("Maaf stok saat ini sudah 0, sehingga tidak bisa dikurangi.\n")
                while True:
                    perbarui_lagi = input("Apakah Anda masih ingin memperbarui stok barang yang lain? (Y/T): ").upper()
                    if perbarui_lagi == "Y":
                        return perbarui_stok()
                    elif perbarui_lagi == "T":
                        return
                    else:
                        print("Input tidak valid! Masukkan 'Y' untuk Ya atau 'T' untuk Tidak. Silakan ulangi.\n")

        while True:
            stok_kurang = input("Masukkan jumlah stok yang ingin dikurangi: ")
            if stok_kurang.isdigit() == False:
                print("Input tidak valid! Stok hanya boleh berupa angka.\n")
                continue
            stok_kurang = int(stok_kurang)
            if stok_kurang == 0:
                print("Input tidak valid! Perubahan stok tidak boleh bernilai 0.\n")
                continue
            if stok_sekarang - stok_kurang < 0:
                print("Maaf, stok", stok_sekarang, "tidak bisa dikurangi sebanyak", stok_kurang, "\n")
                continue
            if stok_sekarang - stok_kurang < 3:
                print("\nPERINGATAN !!!")
                print("Stok barang", inventaris[id_update][0], "saat ini sangat minim (kurang dari 3 pcs).")
                print("Segera lakukan pembelian / restock.")

            inventaris[id_update][2] = inventaris[id_update][2] - stok_kurang
            print("\nSTOK BERHASIL DIKURANGI!")
            print("STOK BARANG SEKARANG")
            print("ID Barang  :", id_update)
            print("Nama       :", inventaris[id_update][0])
            print("Harga      : Rp", inventaris[id_update][1])
            print("Stok       :", inventaris[id_update][2], "pcs")
            print("Kategori   :", inventaris[id_update][3])
            print()
            break

    while True:
        perbarui_lagi = input("Apakah Anda masih ingin memperbarui stok barang yang lain? (Y/T): ").upper()
        if perbarui_lagi == "Y":
            return perbarui_stok()
        elif perbarui_lagi == "T":
            return
        else:
            print("Input tidak valid! Masukkan 'Y' untuk Ya atau 'T' untuk Tidak. Silakan ulangi.\n")

def perbarui_harga():
    print("\nPERBARUI HARGA BARANG")
    while True:
        if len(inventaris) == 0:
            print("\nBelum ada data barang yang dapat diperbarui. Silakan tambah barang terlebih dahulu pada menu ke - 4.")
            return
        id_update = input("Masukkan ID barang yang ingin diperbarui harganya: ")
        if id_update == "":
            print("Input tidak valid! ID tidak boleh kosong. Silakan ulangi.\n")
            continue
        if id_update.isdigit() == False:
            print("Input tidak valid! ID hanya boleh berisi angka positif. Silakan ulangi.\n")
            continue
        if id_update not in inventaris:
            print("Barang tidak ditemukan. Silakan masukkan ID yang sesuai.\n")
            continue
        break

    while True:
        print("\nHARGA BARANG SEMENTARA")
        print("ID Barang   :", id_update)
        print("Nama Barang :", inventaris[id_update][0])
        print("Harga       : Rp", inventaris[id_update][1])
        print("Stok        :", inventaris[id_update][2], "pcs")
        print("Kategori    :", inventaris[id_update][3])
        print()

        harga_sekarang = inventaris[id_update][1]
        print("Silakan masukkan pilihan di bawah ini, harga barang bertambah atau berkurang.")
        print("1. Menambah harga")
        print("2. Mengurangi harga")
        while True:
            pilihan_harga = input("Masukkan pilihan (hanya di nomor 1 atau 2): ")
            if pilihan_harga.isdigit() == False:
                print("Input tidak valid! Pilihan hanya boleh berupa angka. \n")
                continue
            pilihan_harga = int(pilihan_harga)
            if pilihan_harga not in (1, 2):
                print("Input tidak valid! Pilih hanya di nomor 1 atau 2.\n")
                continue
            break

        if pilihan_harga == 1:
            while True:
                harga_tambah = input("Masukkan berapa harga yang ingin ditambah (minimal 100 rupiah ya!): ")
                if harga_tambah == "":
                    print("Input tidak valid! Harga tidak boleh kosong.\n")
                    continue
                if harga_tambah.isdigit() == False:
                    print("Input tidak valid! Harga hanya boleh berupa angka.\n")
                    continue
                harga_tambah = int(harga_tambah)
                if harga_tambah == 0:
                    print("Input tidak valid! Nilai perubahan tidak boleh 0.\n")
                    continue
                if harga_tambah < 100:
                    print("Input tidak valid! Untuk penambahan harga, nilai harus minimal 100 rupiah. Silakan ulangi.\n")
                    continue
                if inventaris[id_update][1] + harga_tambah > 6000000:
                    print("\nInput tidak valid! Hasil akhir harga tidak boleh lebih dari 6.000.000 rupiah.\n")
                    continue
                inventaris[id_update][1] = inventaris[id_update][1] + harga_tambah
                print("\nHARGA BERHASIL DITAMBAH!")
                print("HARGA BARANG SEKARANG")
                print("ID Barang  :", id_update)
                print("Nama       :", inventaris[id_update][0])
                print("Harga      : Rp", inventaris[id_update][1])
                print("Stok       :", inventaris[id_update][2], "pcs")
                print("Kategori   :", inventaris[id_update][3])
                print()
                break

        elif pilihan_harga == 2:
            if harga_sekarang < 350:
                print("Harga saat ini kurang dari 350.")
                print("Pengurangan harga tidak diperbolehkan karena minimal pengurangan adalah 100 rupiah dan harga tidak boleh kurang dari 250 rupiah.\n")
                while True:
                    perbarui_lagi = input("Apakah Anda masih ingin memperbarui harga barang yang lain? (Y/T): ").upper()
                    if perbarui_lagi == "Y":
                        return perbarui_harga()
                    elif perbarui_lagi == "T":
                        return
                    else:
                        print("Input tidak valid! Masukkan 'Y' untuk Ya atau 'T' untuk Tidak.\n")

            while True:
                harga_kurang = input("Masukkan jumlah harga yang ingin dikurangi (minimal 100 rupiah, dan hasil akhir tidak boleh < 250): ")
                if harga_kurang == "":
                    print("Input tidak valid! Harga tidak boleh kosong.\n")
                    continue
                if harga_kurang.isdigit() == False:
                    print("Input tidak valid! Harga hanya boleh berupa angka.\n")
                    continue
                harga_kurang = int(harga_kurang)
                if harga_kurang == 0:
                    print("Input tidak valid! Nilai perubahan tidak boleh 0.\n")
                    continue
                if harga_kurang < 100:
                    print("Input tidak valid! Untuk pengurangan harga, nilai harus minimal 100 rupiah. Silakan ulangi.\n")
                    continue
                if harga_sekarang - harga_kurang < 250:
                    print("Maaf, pengurangan ini membuat harga kurang dari 250 rupiah. Silakan masukkan nilai yang lebih kecil.\n")
                    continue
                inventaris[id_update][1] = inventaris[id_update][1] - harga_kurang
                print("\nHARGA BERHASIL DIKURANGI!")
                print("HARGA BARANG SEKARANG")
                print("ID Barang  :", id_update)
                print("Nama       :", inventaris[id_update][0])
                print("Harga      : Rp", inventaris[id_update][1])
                print("Stok       :", inventaris[id_update][2], "pcs")
                print("Kategori   :", inventaris[id_update][3])
                print()
                break

        while True:
            perbarui_lagi = input("Apakah Anda masih ingin memperbarui harga barang yang lain? (Y/T): ").upper()
            if perbarui_lagi == "Y":
                return perbarui_harga()
            elif perbarui_lagi == "T":
                return
            else:
                print("Input tidak valid! Masukkan 'Y' untuk Ya atau 'T' untuk Tidak. Silakan ulangi.\n")

def hapus_barang():
    print("\nHAPUS BARANG")
    while True:
        if len(inventaris) == 0:
            print("\nBelum ada data barang yang dapat dihapus. Silakan tambah barang terlebih dahulu pada menu ke - 4.")
            return
        id_hapus = input("Masukkan ID barang yang ingin dihapus: ")
        if id_hapus == "":
            print("Input tidak valid! ID tidak boleh kosong. Silakan ulangi.\n")
            continue
        if id_hapus.isdigit() == False:
            print("Input tidak valid! ID hanya boleh berisi angka. Silakan ulangi.\n")
            continue
        if id_hapus in inventaris:
            del inventaris[id_hapus]
            print("\nBarang berhasil dihapus!")
            break
        else:
            print("\nBarang tidak ditemukan.\n")
            continue

    data_baru = {}
    nomor_baru = 1
    for nilai in inventaris.values():
        data_baru[str(nomor_baru)] = nilai
        nomor_baru = nomor_baru + 1
    inventaris.clear()
    inventaris.update(data_baru)
    print("ID barang telah diperbarui dan dimulai kembali dari 1.\n")

    while True:
        hapus_lagi = input("Apakah Anda masih ingin menghapus barang yang lain? (Y/T): ").upper()
        if hapus_lagi == "Y":
            return hapus_barang()
        elif hapus_lagi == "T":
            return
        else:
            print("Input tidak valid! Masukkan 'Y' untuk Ya atau 'T' untuk Tidak. Silakan ulangi.\n")

while True:
    print()
    print("MENU UTAMA PROGRAM INVENTARIS BARANG")
    print("1. Tampilkan Semua Barang (Read)")
    print("2. Cari Barang Berdasarkan ID")
    print("3. Cari Barang Berdasarkan Kategori (Sortir)")
    print("4. Tambah Barang Baru (Create)")
    print("5. Perbarui Stok Barang (Update)")
    print("6. Perbarui Harga Barang (Update)")
    print("7. Hapus Barang (Delete)")
    print("8. Selesai, Keluar dari Program")
    pilihan = input("\nSilakan pilih menu (Hanya di Nomor 1-8): ")
    try:
        pilihan = int(pilihan)
        if pilihan < 1 or pilihan > 8:
            print("\nInput tidak valid! Silakan pilih menu nomor 1 hingga 8.")
            continue
    except:
        print("\nInput tidak valid! Pastikan hanya memasukkan angka, bukan huruf atau simbol. Silakan coba lagi.")
        continue
    if pilihan == 1:
        tampilkan_semua()
    elif pilihan == 2:
        cari_barang()
    elif pilihan == 3:
        cari_kategori()
    elif pilihan == 4:
        tambah_barang()
    elif pilihan == 5:
        perbarui_stok()
    elif pilihan == 6:
        perbarui_harga()
    elif pilihan == 7:
        hapus_barang()
    elif pilihan == 8:
        while True:
            keluar = input("\nApakah Anda benar-benar ingin mengakhiri program Inventaris Barang? (Y/T): ").upper()
            if keluar == "Y":
                print("\nSELESAI, KELUAR DARI PROGRAM")
                print("Terima kasih! Program Inventaris Barang telah selesai dijalankan.\n")
                exit()
            elif keluar == "T":
                print("\nBaik, program tidak jadi ditutup. Kembali ke menu.")
                break
            else:
                print("\nInput tidak valid! Masukkan 'Y' untuk Ya atau 'T' untuk Tidak. Silakan ulangi.")