# Import modul uuid untuk membuat nilai ID unik secara otomatis.
import uuid
# Import SQLModel dan Field untuk mendefinisikan model tabel produk.
from sqlmodel import SQLModel, Field

# Model Product utama yang dipakai router untuk operasi CRUD.
class Product(SQLModel, table=True):
    # Kolom ID bertipe UUID sebagai primary key dengan generator default otomatis.
    id: uuid.UUID = Field(primary_key=True, default_factory=uuid.uuid4)
    # Kolom nama produk dengan fallback default supaya object tetap valid saat uji coba.
    name: str = Field(default="Product...")
    # Kolom harga produk bertipe integer dengan default 0 untuk mencegah nilai null.
    price: int = Field(default=0)
    # Kolom deskripsi produk dengan default teks placeholder.
    description: str = Field(default="Description...")
