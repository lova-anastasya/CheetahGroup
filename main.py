from input_waktu import ambil_waktu
from countdown_timer import mulai_hitung_mundur

def main():
    print("=== PENGHITUNG MUNDUR (COUNTDOWN TIMER) ===")
    total_detik = ambil_waktu()
    mulai_hitung_mundur(total_detik)

if __name__ == "__main__":
    main()