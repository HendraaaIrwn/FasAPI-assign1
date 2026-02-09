"""add price

Revision ID: c6460fb84bb5
Revises: a5e19bff5d7a
Create Date: 2026-02-09 00:36:50.666910

"""
# Import typing untuk anotasi metadata revision Alembic.
from typing import Sequence, Union

# Import operasi Alembic (`op`) untuk modifikasi schema database.
from alembic import op
# Import SQLAlchemy untuk definisi kolom yang ditambahkan.
import sqlalchemy as sa

# Import sqlmodel dipertahankan agar pola template migration konsisten.
import sqlmodel

# ID revision migration ini.
revision: str = 'c6460fb84bb5'
# Menunjuk revision parent agar urutan migrasi tetap benar.
down_revision: Union[str, Sequence[str], None] = 'a5e19bff5d7a'
# Label branch opsional, tidak digunakan pada migration ini.
branch_labels: Union[str, Sequence[str], None] = None
# Dependency tambahan revision, tidak ada pada migration ini.
depends_on: Union[str, Sequence[str], None] = None


# Upgrade menambahkan perubahan skema baru.
def upgrade() -> None:
    """Upgrade schema."""
    # Menambahkan kolom `price` ke tabel `product`.
    op.add_column(
        # Nama tabel target penambahan kolom.
        'product',
        # Definisi kolom price integer, non-null, default server 0 agar data lama tetap valid.
        sa.Column('price', sa.Integer(), nullable=False, server_default=sa.text("0")),
    )


# Downgrade mengembalikan skema ke kondisi sebelumnya.
def downgrade() -> None:
    """Downgrade schema."""
    # Menghapus kolom `price` dari tabel `product` saat rollback.
    op.drop_column('product', 'price')
