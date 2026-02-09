# Import utilitas SQLAlchemy `table` dan konstanta `true` untuk mendefinisikan model tabel.
from sqlalchemy import table, true
# Import SQLModel sebagai base class model ORM + validasi data.
from sqlmodel import SQLModel
# Import tipe Pydantic untuk deklarasi field model.
from pydantic import BaseModel, Field

# Model Product sederhana; dipetakan sebagai tabel database via argumen `table=true`.
class Product(SQLModel, table=true):
    # Field ID dijadikan primary key agar setiap baris data produk unik.
    id: str = Field(primary_key=True)
