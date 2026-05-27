# 📱 Kalkulator Statistik Deskriptif

Aplikasi Android kalkulator statistik deskriptif yang dibangun menggunakan **Python** dan **Kivy**, di-*build* menjadi APK menggunakan **Buildozer**.

---

## 📥 Download APK

> File APK sudah tersedia langsung di repository ini.

**[⬇ Kalkulator_Statistik-debug.apk](./Kalkulator_Statistik-debug.apk)**

Cara install di HP Android:
1. Download file APK di atas
2. Buka file APK dari HP
3. Aktifkan **Install from unknown sources** di pengaturan Android
4. Tap **Install**

---

## ✨ Fitur Aplikasi

### 🔢 Calculator
Kalkulator matematika dasar dengan tampilan modern dark theme.
- Operasi: penjumlahan, pengurangan, perkalian, pembagian, persen
- Tombol **C** untuk hapus semua
- Tombol **X** untuk hapus satu karakter
- Tampilan ekspresi dan hasil secara real-time

### 📊 Statistics Calculator
Kalkulator statistik deskriptif lengkap.
- Input data angka dipisah koma atau spasi
- Numpad dengan desain tombol bulat
- Tombol **=** untuk hitung, **C** untuk reset

**Hasil yang dihitung otomatis:**

| Output | Keterangan |
|--------|-----------|
| Mean | Rata-rata data |
| Median | Nilai tengah data |
| Modus | Nilai yang paling sering muncul |
| Nilai Minimum | Nilai terkecil |
| Nilai Maksimum | Nilai terbesar |
| Range | Selisih nilai maks dan min |
| Varians | Ukuran sebaran data |
| Standar Deviasi | Akar dari varians |
| Jumlah Data | Banyaknya data |
| Total | Jumlah semua nilai |

---

## 🎬 Splash Screen

Animasi pembuka saat aplikasi pertama dibuka:
- Logo muncul dengan efek **scale-in bounce**
- Dua ring merah **pulse** mengembang dan fade
- Loading bar merah mengisi dari kiri ke kanan
- Otomatis masuk ke halaman utama

---

## 🛠️ Teknologi

| Komponen | Detail |
|----------|--------|
| Bahasa | Python 3 |
| Framework UI | Kivy |
| Build APK | Buildozer via Google Colab |
| Target Android | API 21+ (Android 5.0 ke atas) |
| Arsitektur | arm64-v8a, armeabi-v7a |

---

## 📁 Struktur Project

```
kalkulator_statistik/
├── main.py                        # Entry point — menghubungkan semua layar
├── colors.py                      # Tema & palet warna aplikasi
├── functions.py                   # Logika perhitungan statistik
├── buildozer.spec                 # Konfigurasi build Android
├── logo_kalkulator_statistika.png # Logo aplikasi
├── Kalkulator_Statistik-debug.apk # File APK hasil build
│
├── components/
│   ├── CalcButton.py              # Komponen tombol kalkulator
│   ├── TabButton.py               # Komponen tombol tab navigasi
│   └── ResultRow.py               # Komponen baris hasil statistik
│
└── screens/
    ├── SplashScreen.py            # Layar animasi pembuka
    ├── CalcScreen.py              # Layar kalkulator biasa
    ├── StatsScreen.py             # Layar input statistik
    └── ResultsScreen.py           # Layar hasil statistik
```

---

## 🚀 Cara Build APK Sendiri

Build menggunakan **Google Colab** agar tidak perlu install di PC lokal.

1. Buka [Google Colab](https://colab.research.google.com)
2. Upload notebook `build_apk_colab.ipynb`
3. Upload ZIP source code ini
4. Jalankan sel 1 sampai 6 secara berurutan
5. Download APK hasil build di sel 6

> ⏱️ Proses build pertama memakan waktu **20–35 menit**

---

## 👥 Tim Pengembang

Dibuat sebagai proyek kelompok mata kuliah Statistika.
# kalkulator-statistika
