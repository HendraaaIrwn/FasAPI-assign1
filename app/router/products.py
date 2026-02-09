# Import model Product sebagai representasi tabel yang akan dibaca/ditulis di database.
from app.models.database import Product
# Import fungsi `select` SQLModel untuk membuat query SELECT.
from sqlmodel import select
# Import `count` untuk membuat counter ID sederhana di memori (saat ini tidak dipakai).
from itertools import count
# Import dependency query params standar untuk endpoint list produk.
from app.utils.query_params import standard_params
# Import dependency session database agar endpoint bisa akses DB.
from app.models.engine import get_db

# Import komponen FastAPI untuk router, status code, parameter request, dependency, dan error handling.
from fastapi import APIRouter, status, Query, Header, Depends, status, HTTPException
# Import schema request/response produk untuk validasi dan serialisasi data API.
from app.schema.serializer import ProductResponse, ProductRequest

# Membuat router produk dengan tag `Products` agar dokumentasi endpoint terkelompok.
products_router = APIRouter(tags=["Products"])
# Counter ID memori dimulai dari 2; disiapkan sebagai utilitas fallback/non-DB.
product_id_counter = count(start=2)

# Mendefinisikan endpoint GET `/products` dengan status 200.
@products_router.get("/products", status_code=status.HTTP_200_OK)
# Handler list produk menerima query params, header token, dan dependency DB session.
def get_products(params=Depends(standard_params), token: str = Header(default=None), db=Depends(get_db)):
    # Menyusun query untuk mengambil semua baris dari tabel Product.
    stmt = select(Product)
    # Mengeksekusi query menggunakan session database yang di-inject oleh FastAPI.
    result = db.exec(stmt)
    # Mengambil seluruh hasil query menjadi list object Product.
    products = result.all()

    # Mengembalikan data produk apa adanya (belum dibungkus response envelope).
    return products

# Mendefinisikan endpoint GET detail produk berdasarkan `product_id` dari path.
@products_router.get("/products/{product_id}")
# Handler detail produk saat ini masih mengembalikan data dummy, belum query database.
def get_product_by_id(product_id: int):
    # Mengembalikan ProductResponse agar format output konsisten dan tervalidasi.
    return ProductResponse(
        # Menyalin ID dari path parameter ke payload response.
        id=product_id,
        # Membuat nama produk dummy berdasarkan ID untuk memudahkan identifikasi.
        name=f"Product {product_id}",
        # Memberikan harga dummy sebagai contoh field numerik.
        price=10.99,
        # Memberikan deskripsi dummy agar endpoint bisa diuji cepat.
        description=f"This is product {product_id}.",
    )


# Mendefinisikan endpoint POST `/products` untuk membuat produk baru.
@products_router.post("/products", status_code=status.HTTP_201_CREATED)
# Handler create menerima body tervalidasi dan session DB dari dependency.
def create_product(body: ProductRequest, db=Depends(get_db)):
    # Blok try/except dipakai untuk menangkap error DB dan mengembalikan HTTP error yang rapi.
    try:
        # Membentuk object Product dari data request sebelum disimpan ke database.
        new_product = Product(name=body.name, price=body.price, description=body.description)
        # Menambahkan object baru ke session transaksi.
        db.add(new_product)
        # Commit transaksi agar data benar-benar tersimpan ke DB.
        db.commit()
        # Refresh object agar field generated (mis. ID) terisi nilai terbaru dari DB.
        db.refresh(new_product)

        # Mengembalikan pesan sukses dan data produk yang baru dibuat.
        return {"message": "Product created Successfully!", "product": new_product}

    # Menangkap exception generik agar client mendapat respons HTTP 500 bila terjadi kegagalan.
    except Exception as err:
        # Melempar HTTPException 500 dengan detail pesan error asli untuk debugging awal.
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(err))

# Mendefinisikan endpoint PATCH untuk simulasi update produk berdasarkan ID.
@products_router.patch("/products/{product_id}")
# Handler update ini masih placeholder; belum melakukan update ke database.
def update_product(product_id):
    # Mengembalikan pesan statis sebagai indikator bahwa endpoint patch terpasang.
    return {"message": f"Product {product_id} has been updated."}

# Rencana endpoint delete produk (dikomentari) yang belum selesai ditulis.
# @products_router.delete("/products/{product_id}", status_code=status.HTTP_
