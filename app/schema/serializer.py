# Import BaseModel dari Pydantic untuk validasi dan serialisasi data API.
from pydantic import BaseModel

# Schema response produk untuk memastikan format output endpoint produk konsisten.
class ProductResponse(BaseModel):
    # ID produk pada response; dipakai client untuk identifikasi resource.
    id: int
    # Nama produk wajib ada agar informasi utama produk selalu tersedia.
    name: str
    # Harga produk opsional untuk mengakomodasi data yang belum memiliki harga.
    price: float | None = None
    # Deskripsi opsional agar response tetap valid meski deskripsi belum diisi.
    description: str | None = None


# Schema request pembuatan/ubah produk untuk memvalidasi input dari client.
class ProductRequest(BaseModel):
    # Nama produk wajib diisi karena merupakan atribut inti.
    name: str
    # Harga opsional sehingga request tetap diterima saat harga belum ditentukan.
    price: float | None = None
    # Deskripsi opsional untuk fleksibilitas payload client.
    description: str | None = None

# Schema request login untuk endpoint autentikasi.
class LoginRequest(BaseModel):
    # Email pengguna sebagai identifier login.
    email: str
    # Password pengguna untuk verifikasi kredensial.
    password: str
