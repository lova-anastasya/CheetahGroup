import time

def mulai_hitung_mundur(total_detik):
    print("\nTimer dimulai...")
    while total_detik > 0:
        menit, detik = divmod(total_detik, 60)
        print(f"\rSisa waktu: {menit:02d}:{detik:02d}", end="", flush=True)
        time.sleep(1)
        total_detik -= 1
    print("\rSisa waktu: 00:00")
    print("\nWaktu Habis! ⏰")