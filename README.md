# Odoo Programming — Learning Journey

Repository dokumentasi proses belajar Odoo 19 Development, dari environment setup sampai membangun custom module.

## Tujuan

Belajar Odoo Development secara terstruktur untuk mencapai kompetensi:
> Familiar with Odoo 19 Development and Custom Module Development

## Tech Stack

- Odoo 19 (Community Edition)
- Python 3.12
- PostgreSQL 15
- macOS (Intel)

## Struktur Repository
odoo-programming/
├── custom-addons/ # Custom modules Odoo yang dibuat selama belajar
├── docs/ # Roadmap belajar & progress log
├── odoo.conf # Konfigurasi Odoo (local development)
└── .gitignore

Catatan: source code Odoo (`odoo19/`) dan virtual environment (`venv/`) tidak disertakan di repo ini karena ukurannya besar dan bukan hasil kerja sendiri. Lihat `docs/progress.md` untuk cara setup ulang environment dari nol.

## Progress Belajar

Lihat detail lengkap di [`docs/progress.md`](docs/progress.md)

- [x] Phase 1 — Setup Environment
- [x] Phase 2 — Python Refresh
- [x] Phase 3 — Odoo Fundamentals
- [x] Phase 4 — ORM & Models
- [ ] Phase 5 — XML Views
- [ ] Phase 6 — Security
- [ ] Phase 7 — Business Logic
- [ ] Phase 8 — Complete Project (Library Management System)
- [ ] Phase 9 — Testing & Git
- [ ] Phase 10 — API & Deployment

## Hasil Modul

- **my_first_module** — modul custom pertama (`custom-addons/my_first_module/`): struktur module, `__init__.py`, dan `__manifest__.py`.
- **Model ORM** — model `Student`, `Teacher`, dan `Course` dengan relasi Many2one, One2many, dan Many2many; CRUD dasar diuji lewat Odoo shell dan terbukti tersimpan di PostgreSQL.
