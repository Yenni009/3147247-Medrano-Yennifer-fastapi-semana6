from sqlalchemy import Column, Integer, String, Float
from .database import Base

class Diagnostico(Base):
    __tablename__ = "diagnosticos"

    id = Column(Integer, primary_key=True, index=True)
    descripcion = Column(String, nullable=False)
    nivel_gravedad = Column(String, nullable=False)
    costo_estimado = Column(Float, nullable=False)
    tiempo_estimado = Column(String, nullable=False)  

