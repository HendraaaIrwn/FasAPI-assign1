"""${message}

Revision ID: ${up_revision}
Revises: ${down_revision | comma,n}
Create Date: ${create_date}

"""
# Import typing untuk anotasi metadata revision pada file migration yang digenerate.
from typing import Sequence, Union

# Import operasi Alembic untuk menulis perintah upgrade/downgrade.
from alembic import op
# Import SQLAlchemy untuk definisi kolom/tabel pada migration baru.
import sqlalchemy as sa
# Sisipkan import tambahan yang ditemukan Alembic saat autogenerate.
${imports if imports else ""}
# Import sqlmodel agar type helper SQLModel tersedia di migration hasil template.
import sqlmodel

# Simpan ID revision baru yang dihasilkan Alembic.
revision: str = ${repr(up_revision)}
# Simpan parent revision untuk menjaga urutan rantai migration.
down_revision: Union[str, Sequence[str], None] = ${repr(down_revision)}
# Simpan label branch bila digunakan pada workflow branching migration.
branch_labels: Union[str, Sequence[str], None] = ${repr(branch_labels)}
# Simpan dependency revision bila migration bergantung ke branch lain.
depends_on: Union[str, Sequence[str], None] = ${repr(depends_on)}


# Fungsi upgrade akan diisi perubahan schema saat generate migration.
def upgrade() -> None:
    """Upgrade schema."""
    # Sisipkan skrip upgrade hasil autogenerate; fallback `pass` bila tidak ada perubahan.
    ${upgrades if upgrades else "pass"}


# Fungsi downgrade akan diisi rollback dari perubahan upgrade.
def downgrade() -> None:
    """Downgrade schema."""
    # Sisipkan skrip downgrade hasil autogenerate; fallback `pass` bila tidak ada perubahan.
    ${downgrades if downgrades else "pass"}
