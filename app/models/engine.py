# Import Session dan create_engine untuk membuat koneksi database serta session transaksi.
from sqlmodel import Session, create_engine

# Membuat engine SQLite lokal ke file `database.db` sebagai backend penyimpanan.
engine = create_engine("sqlite:///database.db")


# Dependency generator untuk menyediakan session database ke endpoint FastAPI.
def get_db():
    # Membuka session terikat ke engine dalam context manager agar auto-close setelah dipakai.
    with Session(bind=engine) as session:
        # Mengembalikan session melalui `yield` supaya FastAPI mengelola lifecycle dependency.
        yield session
