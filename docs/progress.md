# Odoo Programming — Progress Log

## Info Environment

- Mac: Intel (x86_64), macOS 14.8.5
- Folder project: `~/Projects/odoo-programming/`
- Database: `belajar_odoo` | Login: `admin@test.com` / `admin123`
- Master password: `4tus-nx2b-225k`

---

## Progress

- [x] **Phase 1 — Setup Environment** (Homebrew, Python 3.12, PostgreSQL 15, venv, Odoo 19 source, database jalan di localhost:8069)
- [x] **Phase 2 — Python Refresh** (Variables, Functions, Lists/Loops, Conditions, Class/OOP, Inheritance — semua dipraktikkan di `latihan/`)
- [x] **Phase 3 — Odoo Fundamentals** (struktur module, `__init__.py` & `__manifest__.py`, create/install/uninstall module custom pertama: `my_first_module`)
- [x] **Phase 4 — ORM & Models** (model `Student`, `Teacher`, `Course` di `custom-addons/my_first_module/models/`; relasi Many2one, One2many, Many2many; CRUD dasar via Odoo shell — terbukti nyata di PostgreSQL)
- [ ] Phase 5 — XML Views
- [ ] Phase 6 — Security
- [ ] Phase 7 — Business Logic
- [ ] Phase 8 — Complete Project (Library Management System)
- [ ] Phase 9 — Testing & Git
- [ ] Phase 10 — API & Deployment

---

## Rutinitas Setiap Sesi

### Mulai belajar

cd ~/Projects/odoo-programming
brew services start postgresql@15 # kalau perlu
source venv/bin/activate
python odoo19/odoo-bin -c odoo.conf

Buka `http://localhost:8069`. Kirim ke Claude: **"lanjut dari progress.md"** + paste isi file ini.

### Selesai belajar

- Stop server: `Ctrl + C` di terminal
- (Opsional) commit & push perubahan ke GitHub:

git add .
git commit -m "progress: <ringkas apa yang dikerjakan>"
git push
