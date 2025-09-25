from pydantic import BaseModel

class DiagnosticoBase(BaseModel):
    descripcion: str
    nivel_gravedad: str
    costo_estimado: float
    tiempo_estimado: str 

class DiagnosticoCreate(DiagnosticoBase):
    pass

class DiagnosticoResponse(DiagnosticoBase):
    id: int

    class Config:
        orm_mode = True  

