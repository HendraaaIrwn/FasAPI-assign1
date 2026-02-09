"""Init SQLModel Migrations

Revision ID: a5e19bff5d7a
Revises:
Create Date: 2026-02-08 23:35:19.003256

"""
# Import typing untuk anotasi variabel metadata revision Alembic.
from typing import Sequence, Union

# Import operasi Alembic (`op`) untuk menjalankan perubahan skema.
from alembic import op
# Import SQLAlchemy type builder untuk definisi kolom tabel.
import sqlalchemy as sa

# Import sqlmodel type helper agar type AutoString tersedia saat autogenerate.
import sqlmodel

# ID revision unik yang menandai migration ini.
revision: str = 'a5e19bff5d7a'
# Menandai ini revision pertama karena tidak punya parent revision.
down_revision: Union[str, Sequence[str], None] = None
# Label branch opsional; None berarti tidak ada branch khusus.
branch_labels: Union[str, Sequence[str], None] = None
# Dependency revision opsional; None berarti tidak bergantung migration lain.
depends_on: Union[str, Sequence[str], None] = None


# Fungsi upgrade dipanggil saat migrasi maju ke revision ini.
def upgrade() -> None:
    """Upgrade schema."""
    # Membuat tabel `product` sebagai tabel awal model Product.
    op.create_table(
        # Nama tabel yang akan dibuat di database.
        'product',
        # Kolom `id` bertipe UUID dan wajib terisi.
        sa.Column('id', sa.Uuid(), nullable=False),
        # Kolom `name` bertipe string otomatis SQLModel dan wajib terisi.
        sa.Column('name', sqlmodel.sql.sqltypes.AutoString(), nullable=False),
        # Kolom `description` bertipe string dan wajib terisi.
        sa.Column('description', sqlmodel.sql.sqltypes.AutoString(), nullable=False),
        # Menetapkan kolom `id` sebagai primary key untuk menjaga keunikan baris.
        sa.PrimaryKeyConstraint('id')
    )


# Fungsi downgrade dipanggil saat rollback keluar dari revision ini.
def downgrade() -> None:
    """Downgrade schema."""
    # Menghapus tabel `product` agar schema kembali ke kondisi sebelum revision ini.
    op.drop_table('product')
