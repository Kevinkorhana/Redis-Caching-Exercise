import time
from weather_api import get_weather

print("=== MEMULAI PENGUJIAN REDIS CACHING ===\n")

# Panggilan Pertama - Harus Lambat (Sekitar 2 detik karena hit ke API/Sleep)
print("Mengambil data cuaca Jakarta untuk pertama kali...")
start = time.time()
result1 = get_weather("Jakarta")
time1 = time.time() - start
print(f"Hasil 1: {result1}")
print(f"First call response time: {time1:.2f}s\n")

print("-" * 50 + "\n")

# Panggilan Kedua - Harus Sangat Cepat (< 0.05 detik karena mengambil dari Redis)
print("Mengambil data cuaca Jakarta untuk kedua kali (harusnya instant)...")
start = time.time()
result2 = get_weather("Jakarta")
time2 = time.time() - start
print(f"Hasil 2: {result2}")
print(f"Second call (cached) response time: {time2:.2f}s\n")

# Hitung persentase peningkatan performa
improvement = ((time1 - time2) / time1) * 100
print(f"🚀 Peningkatan Performa Kecepatan: {improvement:.2f}% lebih cepat!")