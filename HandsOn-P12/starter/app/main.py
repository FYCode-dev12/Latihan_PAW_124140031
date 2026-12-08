from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import get_db
from models import Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"], allow_methods=["*"], allow_headers=["*"])


class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)


class MatkulOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    kode: str
    nama: str
    sks: int


@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(db: Session = Depends(get_db)):
    return db.scalars(select(Matkul).order_by(Matkul.id)).all()


@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah_matkul(data: MatkulIn, db: Session = Depends(get_db)):
    ada = db.scalar(select(Matkul).where(Matkul.kode == data.kode))
    if ada:
        raise HTTPException(status_code=409, detail="Kode matkul sudah ada")
    baru = Matkul(kode=data.kode, nama=data.nama, sks=data.sks)
    db.add(baru)
    db.commit()
    db.refresh(baru)
    return baru