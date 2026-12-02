def ambil_waktu():
    while True:
        try:
            menit = int(input("Masukkan jumlah menit : "))
            detik = int(input("Masukkan jumlah detik : "))
            if menit < 0 or detik < 0:
                print("Waktu tidak boleh negatif, coba lagi.\n")
                continue
            total = (menit * 60) + detik
            if total == 0:
                print("Total waktu harus lebih dari 0 detik.\n")
                continue
            return total
        except ValueError:
            print("Input harus berupa angka bulat!\n")