# Flask Web Template – Login & Dashboard

Project ini adalah **contoh aplikasi web sederhana menggunakan Flask (Python)** yang menerapkan:

* Struktur template **partials & layout**
* Sistem **login & logout menggunakan session**
* **Dashboard terlindungi** (hanya bisa diakses setelah login)

Project ini cocok untuk:

* Pembelajaran web backend Python
* Demo Flask untuk pembelajar pemula
* Dasar pengembangan web + autentikasi

---

## 🚀 Fitur Utama

* ✅ Flask routing (public & protected page)
* ✅ Template engine **Jinja2**
* ✅ Partials (`header`, `nav`, `footer`)
* ✅ Login & logout (session-based)
* ✅ Middleware `login_required`
* ✅ Struktur rapi & scalable

---

## 📁 Struktur Folder

```
python-web/
│ app.py
└─ templates/
   ├─ layouts/
   │  └─ main.html
   ├─ partials/
   │  ├─ header.html
   │  ├─ nav.html
   │  └─ footer.html
   └─ pages/
      ├─ home.html
      ├─ about.html
      ├─ gallery.html
      ├─ contact.html
      ├─ login.html
      └─ dashboard.html
```

---

## ⚙️ Instalasi & Menjalankan Project

### 1️⃣ Pastikan Python sudah terinstal

```bash
python --version
```

### 2️⃣ Install Flask

```bash
pip install flask
```

### 3️⃣ Jalankan aplikasi

```bash
python app.py
```

### 4️⃣ Buka di browser

```
http://localhost:5000
```

---

## 🔐 Login Default

Gunakan akun berikut untuk login:

```
Username : admin
Password : 12345
```

> ⚠️ **Catatan:** Login ini masih hardcode dan hanya untuk pembelajaran.

---

## 🔁 Alur Aplikasi

1. User membuka halaman public (Home, About, dll)
2. User klik **Login**
3. Login berhasil → redirect ke **Dashboard**
4. Dashboard hanya bisa diakses jika session aktif
5. Logout → session dihapus

---

## 🧠 Konsep yang Digunakan

* **Flask Session** → menyimpan status login
* **Decorator (`login_required`)** → proteksi halaman
* **Jinja2 Template Inheritance** → layout & partials
* **Separation of concerns** → routing vs UI

---

## 🛠️ Catatan Pengembangan Lanjutan

Beberapa peningkatan yang disarankan:

* 🔐 Login pakai database (SQLite / MySQL)
* 🔑 Hash password (`werkzeug.security`)
* 👥 Role user (admin / user)
* 📊 Dashboard layout terpisah
* 🔌 Integrasi API / AI

---

## 📚 Cocok Untuk Pembelajaran

Project ini sangat cocok digunakan sebagai:

* Modul pengenalan Flask
* Latihan backend Python
* Dasar web authentication
* Perbandingan dengan Laravel / Node.js

---

## 📄 Lisensi

Project ini bebas digunakan untuk **edukasi & pembelajaran**.

---

✨ Dibuat dengan Flask & Python
