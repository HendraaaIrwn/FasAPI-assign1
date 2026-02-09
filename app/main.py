# Import router stores supaya endpoint stores bisa diregistrasikan ke aplikasi utama.
from app.router.stores import stores_router
# Import router auth untuk mengelompokkan endpoint login/autentikasi.
from app.router.auth import auth_router
# Import simbol `N` dari tkinter; saat ini tidak dipakai, kemungkinan sisa eksperimen.
from tkinter import N
# Import kelas FastAPI sebagai fondasi aplikasi web API.
from fastapi import FastAPI
# Import helper Scalar agar dokumentasi API bisa ditampilkan dengan UI Scalar.
from scalar_fastapi import get_scalar_api_reference
# Import schema request/response produk; dipakai pada contoh endpoint yang dikomentari.
from app.schema.serializer import ProductResponse, ProductRequest
# Import object settings agar nama aplikasi dan versi bisa dikonfigurasi terpusat.
from app.core.setting import settings
# Import router produk agar endpoint produk tersedia di aplikasi.
from app.router.products import products_router

# Membuat instance aplikasi FastAPI sebagai entry point seluruh route.
app = FastAPI(
    # Mengisi judul aplikasi dari konfigurasi supaya mudah diganti tanpa ubah kode route.
    title=settings.APP_NAME,
    # Mengisi versi aplikasi dari konfigurasi untuk konsistensi dokumentasi API.
    version=settings.APP_VERSION
)

# Mendaftarkan router produk dengan prefix `/api` agar URL endpoint konsisten.
app.include_router(products_router, prefix="/api")
# Mendaftarkan router auth dengan prefix yang sama untuk pengelompokan endpoint.
app.include_router(auth_router, prefix="/api")
# Mendaftarkan router stores ke aplikasi agar endpoint stores ikut aktif.
app.include_router(stores_router, prefix="/api")

# Mendefinisikan endpoint GET `/scalar` untuk menampilkan halaman dokumentasi Scalar.
@app.get("/scalar")
# Handler untuk menghasilkan konfigurasi tampilan Scalar berdasarkan OpenAPI aplikasi.
def scalar_api_reference():
    # Mengembalikan object response dari helper Scalar agar docs bisa dirender otomatis.
    return get_scalar_api_reference(
        # Mengarahkan Scalar ke URL OpenAPI yang dihasilkan FastAPI.
        openapi_url=app.openapi_url,
        # Menggunakan title aplikasi agar judul docs sinkron dengan konfigurasi app.
        title=app.title
    )

# Contoh endpoint list produk ini dikomentari, biasanya dipakai untuk demo awal routing.
# @app.get("/products/", tags=["products"])
# Fungsi contoh untuk mengembalikan list produk kosong.
# def get_products():
# Return payload statis sebagai placeholder sebelum integrasi database.
#     return {"products": []}

# Contoh endpoint detail produk yang dikomentari; menunjukkan penggunaan path parameter.
# @app.get("/products/{product_id}", tags=["products"], response_model=ProductResponse, summary="Get Product by ID")
# Fungsi contoh untuk membentuk response model berdasarkan `product_id`.
# def get_product_by_id(product_id: int):
# Return data dummy agar pola serialisasi response bisa diuji cepat.
#     return ProductResponse(id=product_id, name=f"product {product_id}", price=10, description="Product Description")

# Contoh endpoint create produk yang dikomentari; menunjukkan validasi body request.
# @app.post("/products", tags=["products"], response_model=ProductResponse)
# Fungsi contoh menerima body dengan schema ProductRequest.
# def create_product(body: ProductRequest):
# Return payload dummy untuk simulasi operasi create.
#     return {"product": {"created": True}}

# Contoh endpoint patch yang dikomentari; menggambarkan pola update resource.
# @app.patch("/products/{product_id}", tags=["products"])
# Fungsi contoh update produk berdasarkan ID dan data tambahan.
# def update_product(product_id: int, product_data):
# Return flag statis bahwa update berhasil.
#     return {"product": {"updated": True}}

# Mendefinisikan endpoint delete produk aktif di level aplikasi utama.
@app.delete("/products/{product_id}", tags=["products"])
# Handler delete sederhana yang menerima ID produk dari URL path.
def delete_product(product_id: int):
    # Mengembalikan konfirmasi statis; belum ada operasi hapus nyata ke database.
    return ({"product": {"deleted": True}})
