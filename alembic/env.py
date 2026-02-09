# Import SQLAlchemy untuk memastikan dependency driver dan type SQL dikenali Alembic.
import sqlalchemy
# Import konfigurasi logging dari file agar log migrasi bisa dikontrol via alembic.ini.
from logging.config import fileConfig

# Import helper untuk membangun engine berdasarkan konfigurasi di alembic.ini.
from sqlalchemy import engine_from_config
# Import strategy pool koneksi database untuk mode migrasi.
from sqlalchemy import pool

# Import context Alembic untuk konfigurasi dan eksekusi migration environment.
from alembic import context
# Import SQLModel agar metadata model aplikasi bisa dipakai autogenerate migration.
from sqlmodel import SQLModel #add kode tambahan
# Import model Product supaya metadata tabel `product` terdaftar saat autogenerate.
from app.models.database import Product

# Mengambil objek konfigurasi Alembic aktif dari context runtime.
config = context.config

# Jika file config tersedia, aktifkan konfigurasi logging berbasis file tersebut.
if config.config_file_name is not None:
    # Terapkan setting logger dari alembic.ini agar output migrasi lebih terstruktur.
    fileConfig(config.config_file_name)

# Menetapkan metadata target agar Alembic tahu struktur tabel yang harus dibandingkan.
target_metadata = SQLModel.metadata #add kode tambahan
# Override URL DB agar migrasi mengarah ke SQLite lokal project ini.
config.set_main_option("sqlalchemy.url", "sqlite:///database.db")  #add kode tambahan


# Menjalankan migration dalam mode offline (tanpa koneksi database langsung).
def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""
    # Ambil database URL dari konfigurasi Alembic.
    url = config.get_main_option("sqlalchemy.url")
    # Konfigurasi context offline dengan URL dan metadata model aplikasi.
    context.configure(
        # URL dipakai untuk merender SQL tanpa membuka koneksi DB.
        url=url,
        # Metadata model dipakai agar diff schema tetap akurat.
        target_metadata=target_metadata,
        # Literal binds membuat parameter SQL ditulis langsung di script output.
        literal_binds=True,
        # Menentukan style parameter SQL named agar output konsisten.
        dialect_opts={"paramstyle": "named"},
    )

    # Mulai transaction context migrasi offline.
    with context.begin_transaction():
        # Eksekusi seluruh langkah migration pada mode offline.
        context.run_migrations()


# Menjalankan migration dalam mode online (dengan koneksi DB aktif).
def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""
    # Bangun engine connectable dari section konfigurasi aktif Alembic.
    connectable = engine_from_config(
        # Ambil section config, fallback ke dict kosong bila tidak ada.
        config.get_section(config.config_ini_section, {}),
        # Prefix key konfigurasi SQLAlchemy di file ini adalah `sqlalchemy.`.
        prefix="sqlalchemy.",
        # Gunakan NullPool agar koneksi tidak disimpan lama dalam proses migrasi.
        poolclass=pool.NullPool,
    )

    # Buka koneksi database nyata untuk menjalankan migration DDL.
    with connectable.connect() as connection:
        # Konfigurasi context Alembic agar memakai koneksi yang baru dibuka.
        context.configure(
            # Berikan koneksi aktif ke Alembic untuk eksekusi migration.
            connection=connection,
            # Berikan metadata model untuk deteksi perubahan schema.
            target_metadata=target_metadata
        )

        # Mulai transaksi migration online.
        with context.begin_transaction():
            # Jalankan skrip upgrade/downgrade sesuai target revision.
            context.run_migrations()


# Cek apakah Alembic dijalankan dalam mode offline.
if context.is_offline_mode():
    # Jalankan alur offline jika tidak perlu koneksi DB langsung.
    run_migrations_offline()
else:
    # Jalankan alur online untuk eksekusi migration ke database.
    run_migrations_online()
