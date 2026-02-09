# Target `dev` untuk menjalankan server FastAPI mode development dengan auto-reload.
dev:
	# Menjalankan uvicorn melalui `uv run` agar environment dependency project konsisten.
	uv run uvicorn app.main:app --reload

# Target `alembic_init` untuk membuat struktur folder/konfigurasi Alembic pertama kali.
alembic_init:
	# Menjalankan inisialisasi Alembic agar migration system siap dipakai.
	uv run alembic init alembic

# Target `alembic_revision` untuk membuat file migration baru dari perubahan model.
alembic_revision:
	# Autogenerate migration agar perubahan schema dari model terdeteksi otomatis.
	uv run alembic revision --autogenerate -m "Init SQLModel Migrations"

# Target `alembic_migrate` untuk menerapkan seluruh migration hingga revision terbaru.
alembic_migrate:
	# Menjalankan upgrade ke `head` agar database sinkron dengan skema terkini.
	uv run alembic upgrade head
