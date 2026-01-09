from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.db.session import SessionLocal
from src.db import models
from src.core import calculator
from src.api import schemas

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/ingest", response_model=schemas.CalcResult)
def ingest(payload: schemas.IngestPayload, db: Session = Depends(get_db)):
    # store raw
    m = models.Measurement(source=payload.source, data=payload.data)
    db.add(m)
    db.commit()
    db.refresh(m)
    # calculate
    calc = calculator.calculate_emissions(payload.data)
    m.calculated = calc
    db.add(m)
    db.commit()
    db.refresh(m)
    return {"measured_id": m.id, "result": calc}

@router.get("/measurements/{mid}")
def get_measurement(mid: int, db: Session = Depends(get_db)):
    m = db.query(models.Measurement).filter(models.Measurement.id == mid).first()
    if not m:
        raise HTTPException(status_code=404, detail="Not found")
    return {"id": m.id, "timestamp": m.timestamp, "source": m.source, "data": m.data, "calculated": m.calculated}

@router.get("/summary")
def get_summary(db: Session = Depends(get_db)):
    rows = db.query(models.Measurement).all()
    total = 0.0
    by_source = {}
    for r in rows:
        calc = r.calculated or {}
        total += float(calc.get("total_kgCO2e", 0.0))
        by_source.setdefault(r.source, 0.0)
        by_source[r.source] += float(calc.get("total_kgCO2e", 0.0))
    return {"total_kgCO2e": round(total,4), "by_source": by_source, "count": len(rows)}
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.db.session import SessionLocal
from src.db import models
from src.core import calculator
from src.api import schemas

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/ingest", response_model=schemas.CalcResult)
def ingest(payload: schemas.IngestPayload, db: Session = Depends(get_db)):
    # store raw
    m = models.Measurement(source=payload.source, data=payload.data)
    db.add(m)
    db.commit()
    db.refresh(m)
    # calculate
    calc = calculator.calculate_emissions(payload.data)
    m.calculated = calc
    db.add(m)
    db.commit()
    db.refresh(m)
    return {"measured_id": m.id, "result": calc}

@router.get("/measurements/{mid}")
def get_measurement(mid: int, db: Session = Depends(get_db)):
    m = db.query(models.Measurement).filter(models.Measurement.id == mid).first()
    if not m:
        raise HTTPException(status_code=404, detail="Not found")
    return {"id": m.id, "timestamp": m.timestamp, "source": m.source, "data": m.data, "calculated": m.calculated}

@router.get("/summary")
def get_summary(db: Session = Depends(get_db)):
    rows = db.query(models.Measurement).all()
    total = 0.0
    by_source = {}
    for r in rows:
        calc = r.calculated or {}
        total += float(calc.get("total_kgCO2e", 0.0))
        by_source.setdefault(r.source, 0.0)
        by_source[r.source] += float(calc.get("total_kgCO2e", 0.0))
    return {"total_kgCO2e": round(total,4), "by_source": by_source, "count": len(rows)}
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.db.session import SessionLocal
from src.db import models
from src.core import calculator
from src.api import schemas

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/ingest", response_model=schemas.CalcResult)
def ingest(payload: schemas.IngestPayload, db: Session = Depends(get_db)):
    # store raw
    m = models.Measurement(source=payload.source, data=payload.data)
    db.add(m)
    db.commit()
    db.refresh(m)
    # calculate
    calc = calculator.calculate_emissions(payload.data)
    m.calculated = calc
    db.add(m)
    db.commit()
    db.refresh(m)
    return {"measured_id": m.id, "result": calc}

@router.get("/measurements/{mid}")
def get_measurement(mid: int, db: Session = Depends(get_db)):
    m = db.query(models.Measurement).filter(models.Measurement.id == mid).first()
    if not m:
        raise HTTPException(status_code=404, detail="Not found")
    return {"id": m.id, "timestamp": m.timestamp, "source": m.source, "data": m.data, "calculated": m.calculated}

@router.get("/summary")
def get_summary(db: Session = Depends(get_db)):
    rows = db.query(models.Measurement).all()
    total = 0.0
    by_source = {}
    for r in rows:
        calc = r.calculated or {}
        total += float(calc.get("total_kgCO2e", 0.0))
        by_source.setdefault(r.source, 0.0)
        by_source[r.source] += float(calc.get("total_kgCO2e", 0.0))
    return {"total_kgCO2e": round(total,4), "by_source": by_source, "count": len(rows)}
