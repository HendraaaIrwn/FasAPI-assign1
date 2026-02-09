# Import versi pydantic agar versi aplikasi bisa mengikuti versi library yang sedang dipakai.
from pydantic import VERSION
# Import BaseSettings untuk membaca konfigurasi dari environment dan file `.env`.
from pydantic_settings import BaseSettings, SettingsConfigDict

# Kelas Settings menyatukan seluruh konfigurasi aplikasi di satu tempat.
class Settings(BaseSettings):
    # Menyimpan nama aplikasi untuk dipakai di metadata FastAPI dan dokumentasi.
    APP_NAME: str = "FastAPI with Scalar"
    # Menyimpan versi aplikasi; disusun dari versi pydantic agar mudah terlihat lingkungan runtime.
    APP_VERSION: str = f"v{VERSION}"
    # Alternatif versi statis (dikomentari) bila ingin versioning manual.
    # APP_VERSION: str = "1.0.0"

    # Konfigurasi pydantic-settings untuk membaca variabel environment dari file `.env`.
    model_config = SettingsConfigDict(
        # Menentukan nama file env agar deployment/local development konsisten.
        env_file=".env"
    )

# Membuat instance singleton settings supaya bisa diimport ulang tanpa inisialisasi berulang.
settings = Settings()
