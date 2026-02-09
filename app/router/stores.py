# Import dependency helper query params standar agar endpoint stores bisa menerima limit/offset.
from app.utils.query_params import standard_params
# Import schema produk; dipakai untuk contoh response endpoint stores.
from app.schema.serializer import ProductResponse, ProductRequest
# Import komponen FastAPI untuk routing dan dependency injection.
from fastapi import APIRouter, Query, Header, Depends

# Membuat router stores agar endpoint terkait toko terkelompok rapi.
stores_router = APIRouter(tags=["Stores"])

# Mendefinisikan endpoint GET `/stores` untuk demo pembacaan query params.
@stores_router.get("/stores")
# Handler menerima hasil dependency `standard_params` sebagai parameter `params`.
def get_stores(params=Depends(standard_params)):
    # Catatan: endpoint ini mengembalikan data mentah (plain dict) tanpa response model.
    # Cocok ketika butuh Plain data.
    # Mengembalikan nilai query params agar client bisa melihat parameter yang diterima server.
    return {"params": params}

# Mendefinisikan endpoint POST `/stores` sebagai contoh endpoint create.
@stores_router.post("/stores")
# Handler menerima body dengan schema ProductRequest untuk validasi input.
def create_stores(body: ProductRequest):
    # Mengembalikan object ProductResponse statis sebagai contoh bentuk response terstruktur.
    return ProductResponse(
        # Mengisi ID contoh karena data belum disimpan ke database stores khusus.
        id=1,
        # Mengisi nama produk dummy untuk demonstrasi response.
        name="Product Name",
        # Mengisi deskripsi dummy agar semua field terlihat di contoh output.
        description="Product Description",
        # Mengisi harga dummy sebagai bagian response model.
        price=10.0
    )
