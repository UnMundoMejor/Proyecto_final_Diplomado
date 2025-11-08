from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from db.database import Base

class Libro(Base):
    __tablename__ = "libros"

    id = Column(Integer, primary_key=True, index=True)
    portada = Column(String)
    nombre = Column(String, nullable=False)
    descripcion = Column(String)
    # propietario_id = Column(Integer, ForeignKey("usuarios.id", ondelete="CASCADE"))

    # propietario = relationship("Usuario", back_populates="libros")