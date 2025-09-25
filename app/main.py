from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import models, schemas, database  



app = FastAPI(
    title="API Reparación PC",
    description="Gestión de diagnósticos de reparación de computadoras"
)


@app.get("/")
def root():
    return {"message": "Bienvenido al sistema de Reparación PC"}

@app.get("/health")
def health_check():
    return {"status": "sistema_reparacion_pc Bueno"}


@app.post("/tech_diagnostico/", response_model=schemas.DiagnosticoResponse, status_code=status.HTTP_201_CREATED)
def crear_diagnostico(diagnostico: schemas.DiagnosticoCreate, db: Session = Depends(database.get_db)):
    db_diagnostico = models.Diagnostico(**diagnostico.dict())
    db.add(db_diagnostico)
    db.commit()
    db.refresh(db_diagnostico)
    return db_diagnostico

@app.get("/tech_diagnostico/{diagnostico_id}", response_model=schemas.DiagnosticoResponse)
def leer_diagnostico(diagnostico_id: int, db: Session = Depends(database.get_db)):
    diag = db.query(models.Diagnostico).filter(models.Diagnostico.id == diagnostico_id).first()
    if not diag:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Diagnóstico no encontrado")
    return diag

@app.get("/tech_diagnostico/", response_model=list[schemas.DiagnosticoResponse])
def listar_diagnosticos(db: Session = Depends(database.get_db)):
    return db.query(models.Diagnostico).all()

@app.put("/tech_diagnostico/{diagnostico_id}", response_model=schemas.DiagnosticoResponse)
def actualizar_diagnostico(diagnostico_id: int, diagnostico: schemas.DiagnosticoCreate, db: Session = Depends(database.get_db)):
    diag = db.query(models.Diagnostico).filter(models.Diagnostico.id == diagnostico_id).first()
    if not diag:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Diagnóstico no encontrado")
    for key, value in diagnostico.dict().items():
        setattr(diag, key, value)
    db.commit()
    db.refresh(diag)
    return diag

@app.delete("/tech_diagnostico/{diagnostico_id}")
def eliminar_diagnostico(diagnostico_id: int, db: Session = Depends(database.get_db)):
    diag = db.query(models.Diagnostico).filter(models.Diagnostico.id == diagnostico_id).first()
    if not diag:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Diagnóstico no encontrado")
    db.delete(diag)
    db.commit()
    return {"message": "Diagnóstico eliminado"}
