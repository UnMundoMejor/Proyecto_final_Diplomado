from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:posgres@localhost:5432/Libros"

engine = create_engine(DATABASE_URL, echo=True) # Conexion a la base de datos
SessionLocal = sessionmaker(bind=engine) # Crear una sesion para hacer query.

Base = declarative_base() # Para crear las tablas en la bd
from models.libros import Libro
from models.usuarios import Usuario
