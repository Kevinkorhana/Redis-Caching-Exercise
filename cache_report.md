# Laporan Tugas: Implementasi Caching Sederhana dengan Redis

Laporan ini disusun untuk memenuhi kriteria pemenuhan tugas mengenai optimasi waktu respons (*response time*) pemanggilan API menggunakan mekanisme *in-memory caching* Redis pada simulasi data cuaca.

## Kode yang Dimodifikasi (`weather_api.py`)
Optimasi dilakukan dengan menyisipkan pengkondisian cache. Sistem akan memeriksa keberadaan *key* di Redis menggunakan `GET` sebelum mengeksekusi fungsi lama, serta menyimpannya menggunakan `SETEX` jika terjadi situasi *cache miss*.

```python
import requests
import time
import redis
import json

# Inisialisasi koneksi ke Redis Server lokal
try:
    redis_client = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
except Exception as e:
    print(f"Gagal terhubung ke Redis: {e}")

def get_weather(city):
    """Fungsi mengambil data cuaca dengan optimasi Redis Caching"""
    cache_key = f"weather:{city.lower()}"
    
    # 1. Cek apakah data sudah ada di dalam cache Redis
    cached_data = redis_client.get(cache_key)
    if cached_data:
        # Jika ada, langsung kembalikan data dari cache (Sangat Cepat!)
        return json.loads(cached_data)
    
    # 2. Jika tidak ada di cache, lakukan simulasi Slow API Call (2 detik)
    time.sleep(2) 
    
    try:
        response = requests.get(f"[https://api.example.com/weather/](https://api.example.com/weather/){city}")
        weather_data = response.json()
    except Exception:
        # Fallback Mock Data jika URL contoh tidak dapat diakses
        weather_data = {
            "city": city,
            "temperature": "29°C",
            "condition": "Partly Cloudy",
            "updated_at": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        
    # 3. Simpan hasil API call ke dalam Redis Cache selama 5 menit (300 detik)
    redis_client.setex(cache_key, 300, json.dumps(weather_data))
    
    return weather_data

```

## Bukti Pengujian (Screenshot)
![Hasil Pengujian Caching](screenshot.png)