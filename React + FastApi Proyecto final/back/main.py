from fastapi import FastAPI, Depends, HTTPException
# from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from db.database import Base, engine
from db.database import SessionLocal
from models.libros import Libro

app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Cambia "*" por el dominio correcto en producción
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



Base.metadata.create_all(bind=engine)

# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/api/libros")
def select_all(db: Session = Depends(get_db)):
    libros = db.query(Libro).all()
    return libros
    # db.execute("SELECT * FROM")


@app.post("/libros/")
def crear_libro(nombre: str, descripcion: str, portada:str, db: Session = Depends(get_db)):
    nuevo_libro = Libro(nombre=nombre, descripcion=descripcion, portada=portada)
    db.add(nuevo_libro)
    db.commit()
    db.refresh(nuevo_libro)
    return nuevo_libro
# app.get("/", (req, res) => {

# })