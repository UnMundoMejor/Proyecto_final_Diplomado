# import psycopg2
# import os
# from dotenv import load_dotenv
# from psycopg2 import connect, Error
# from SQLAlchemy import 
# # Cargar variables desde el archivo .env
# load_dotenv()

# try:
#     # Obtener credenciales desde el .env
#     connection = connect(
#         host=os.getenv("DB_HOST"),
#         user=os.getenv("DB_USER"),
#         password=os.getenv("DB_PASSWORD"),
#         database=os.getenv("DB_NAME"),
#         port=os.getenv("DB_PORT")
#     )

#     print('CONEXIÓN EXITOSA')

#     # Opcional: activar autocommit
#     connection.autocommit = True  

# except Error as ex:
#     print(f'Error al conectar a PostgreSQL: {ex}')

# finally:
#     # Cerrar la conexión si se estableció correctamente
#     if 'connection' in locals() and connection:
#         connection.close()
#         print("Conexión cerrada")



# import psycopg2

# conexion = psycopg2.connect(database="Libros", user="Postgres", password="posgres", port="5432", host="localhost")
# conexion = psycopg2.connect("dbname=Libros user=postgres password=posgres")


# pool = conexion.cursor() # Lo que te permite ejecutar queries/comando a tu base de datos

# pool.execute("""CREATE TABLE IF NOT EXISTS libros (
#     id SERIAL PRIMARY KEY,
#     titulo VARCHAR(50) NOT NULL,
#     contenido VARCHAR(500)      
# );""")

# conexion.commit()

# PostgreSQL -> SERIAL
# Mysql -> No tiene SERIAL -> INT AUTO_INCREMENT
# SQLite -> Lite
# MongoDB -> JSON


# MariaDB -> deriva de Mysql




# SQLAlchemy
# pip install sqlalchemy psycopg2

# create_engine("postgresql://postgres:password@localhost:5432/test", echo=True) -> Conectar la base de datos

# SQLALCHEMY


from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import sessionmaker

coneccion = create_engine("postgresql://postgres:posgres@localhost:5432/Libros", echo=True)

coneccion.connect()

Base = declarative_base()

# CREATE TABLE
class Libros(Base):
    __tablename__ = "libros"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(50), nullable=False)
    descripcion = Column(String(500), nullable=False)



Base.metadata.create_all(coneccion)


# Session
# sessionmaker

# INSERT INTO
Session = sessionmaker( bind= coneccion) #CREA LA SESSION

session = Session() #EJECUTA LA SESSION

nuevo_libro = Libros(nombre="El principito", descripcion="Lorem ")

session.add(nuevo_libro)

session.commit()

session.close()