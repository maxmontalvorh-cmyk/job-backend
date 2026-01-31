from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Job Finder API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "ok"}

@app.get("/vacantes/computrabajo")
def computrabajo(puesto: str):
    return [
        {
            "titulo": f"{puesto} Junior",
            "empresa": "Empresa Ejemplo SAC",
            "fecha": "Publicado hoy",
            "link": "https://www.computrabajo.com.pe"
        }
    ]
