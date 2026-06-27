from typing import List
 
from fastapi import Depends, FastAPI, HTTPException, Query
from sqlalchemy.orm import Session
 
from database import get_db, test_connection
from models import Person
from schemas import PersonOut
 
app = FastAPI(
    title="API REST AdventureWorks",
    description="API de práctica con FastAPI, SQL Server y AdventureWorks.",
    version="1.0.0",
)
 
 
@app.get("/", tags=["General"])
def home():
    return {
        "message": "API REST con FastAPI y SQL Server",
        "docs": "/docs",
        "health": "/health",
    }
 
 
@app.get("/health", tags=["General"])
def health_check():
    try:
        result = test_connection()
        return {"database": "ok", "test": result}
    except Exception as ex:
        raise HTTPException(
            status_code=500,
            detail=f"No se pudo conectar a SQL Server: {ex}",
        )
 
 
@app.get("/persons", response_model=List[PersonOut], tags=["Persons"])
def read_persons(
    skip: int = Query(0, ge=0, description="Cantidad de registros a omitir"),
    limit: int = Query(10, ge=1, le=100, description="Cantidad máxima de registros"),
    db: Session = Depends(get_db),
):
    persons = (
        db.query(Person)
        .order_by(Person.BusinessEntityID)
        .offset(skip)
        .limit(limit)
        .all()
    )
    return persons
 
 
@app.get("/persons/search", response_model=List[PersonOut], tags=["Persons"])
def search_persons_by_last_name(
    last_name: str = Query(..., min_length=1, description="Apellido o parte del apellido"),
    limit: int = Query(10, ge=1, le=50),
    db: Session = Depends(get_db),
):
    persons = (
        db.query(Person)
        .filter(Person.LastName.like(f"%{last_name}%"))
        .order_by(Person.LastName, Person.FirstName)
        .limit(limit)
        .all()
    )
    return persons
 
 
@app.get("/persons/{business_entity_id}", response_model=PersonOut, tags=["Persons"])
def read_person_by_id(
    business_entity_id: int,
    db: Session = Depends(get_db),
):
    person = (
        db.query(Person)
        .filter(Person.BusinessEntityID == business_entity_id)
        .first()
    )
 
    if person is None:
        raise HTTPException(status_code=404, detail="Persona no encontrada")
 
    return person
