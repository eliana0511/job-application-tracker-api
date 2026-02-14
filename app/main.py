from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal, engine
from . import models, schemas

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Job Application Tracker API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/applications")
def create_application(app_data: schemas.ApplicationCreate, db: Session = Depends(get_db)):
    application = models.Application(**app_data.dict())
    db.add(application)
    db.commit()
    db.refresh(application)
    return application

@app.get("/applications")
def get_applications(db: Session = Depends(get_db)):
    return db.query(models.Application).all()

@app.put("/applications/{app_id}")
def update_application(app_id: int, app_data: schemas.ApplicationUpdate, db: Session = Depends(get_db)):
    application = db.query(models.Application).get(app_id)
    for key, value in app_data.dict(exclude_unset=True).items():
        setattr(application, key, value)
    db.commit()
    return application

@app.delete("/applications/{app_id}")
def delete_application(app_id: int, db: Session = Depends(get_db)):
    application = db.query(models.Application).get(app_id)
    db.delete(application)
    db.commit()
    return {"deleted": True}
