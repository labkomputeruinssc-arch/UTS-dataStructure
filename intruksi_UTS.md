# 📝UTS Struktur Data: Live Coding (Semester 2)

Selamat datang di Ujian Tengah Semester mata kuliah Struktur Data. Ujian ini dirancang untuk menguji kemampuan Anda dalam merancang solusi (C6) menggunakan tipe data fundamental Python.

# ⏳ Informasi Ujian

Waktu: 120 Menit (2 Jam)

Sifat: Open Resource (Dokumentasi & AI diperbolehkan).

Target: Kemurnian penggunaan List, Tuple, Set, dan Dictionary.

# 🎯 Kriteria Penilaian

Total skor maksimal adalah 100 poin, dengan rincian sebagai berikut:

Fungsionalitas (80%): Kode harus menghasilkan output yang benar sesuai skenario yang diminta.

Logika Efisien (20%): Sistem akan mendeteksi penggunaan looping (for atau while) yang tidak perlu.

Peringatan: Khusus pada soal Set dan Dictionary, penggunaan looping akan mengakibatkan pengurangan nilai otomatis sebesar 20 poin meskipun hasil akhirnya benar. Gunakan metode bawaan seperti in, difference(), atau .get().

# 🛠️ Daftar Tugas

Anda harus menyelesaikan 4 file berikut:

problem_1.py: Merancang sistem Log Rotation (List).

problem_2.py: Membuat Audit Trail perbedaan data (Tuple).

problem_3.py: Memeriksa hak akses eksklusif (Set).

problem_4.py: Implementasi Self-Healing Database (Dictionary).

# 🚀 Cara Mengerjakan

Clone repositori ini ke komputer lokal Anda.

Buka folder menggunakan VS Code.

Kerjakan logika fungsi di dalam blok pass pada setiap file problem_*.py.

Uji secara lokal sebelum melakukan push dengan perintah berikut di terminal:

pytest test_1.py
pytest test_2.py
pytest test_3.py
pytest test_4.py


Push hasil pekerjaan Anda ke GitHub:

git add .
git commit -m "Menyelesaikan UTS"
git push origin main


# ⚠️ Catatan Penting

Commit History: Pastikan Anda melakukan commit secara berkala. Riwayat commit yang hanya dilakukan satu kali di akhir waktu ujian akan menjadi indikasi plagiarisme/copy-paste massal.

Autograding: Nilai Anda akan muncul secara otomatis di tab "Actions" pada repositori GitHub Anda setelah Anda melakukan push.

Selamat Bekerja & Gunakan Logika Terbaik Anda!