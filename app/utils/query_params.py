# Import Query dari FastAPI untuk deklarasi query parameter dengan metadata/default.
from fastapi import Query

# Helper dependency query params standar agar endpoint bisa memakai pola limit/offset yang sama.
def standard_params(limit: int | None = Query(default=None), offset: int | None = Query(default=None)):
    # Mengembalikan limit dan offset dalam dict supaya mudah dipakai lintas endpoint.
    return {"limit": limit, "offset": offset}
