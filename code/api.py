# nuevo respecto al de pilar

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# la aplicación web del back
app = FastAPI()

# deja que el front, que está en otra dirección (otro puerto), pueda llamar a esta API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ruta de prueba
@app.get("/health")
def health():
    return {"status": "ok"}
