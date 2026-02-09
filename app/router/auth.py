# Import APIRouter untuk grouping endpoint auth, HTTPException untuk error API, dan status code HTTP standar.
from fastapi import APIRouter, HTTPException, status
# Import schema LoginRequest agar body login tervalidasi otomatis oleh Pydantic.
from app.schema.serializer import LoginRequest



# Membuat router khusus autentikasi dengan tag `Auth` untuk dokumentasi API.
auth_router = APIRouter(tags=["Auth"])

# Mendefinisikan endpoint POST `/login` untuk proses login sederhana.
@auth_router.post("/login")
# Handler login menerima body yang sudah tervalidasi oleh LoginRequest.
def login(body: LoginRequest):
    # Menyalin email dari request untuk validasi kredensial.
    email = body.email
    # Menyalin password dari request untuk validasi.
    password = body.password

    # Memeriksa apakah email cocok dengan akun yang di-hardcode untuk demo.
    if email != "admin@gmail.com":
        # Mengembalikan error 400 jika email tidak ditemukan.
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="email not found")

    # Memeriksa apakah password sesuai untuk akun demo.
    if password != "12345678":
        # Mengembalikan error 401 jika password salah agar autentikasi gagal jelas.
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="password not correct")

    # Jika validasi lolos, kirim response sukses login sederhana.
    return {"messege": "login success"}
