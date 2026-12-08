from sqlalchemy import select
from sqlalchemy.orm import Session

from database import engine
from models import Matkul

with Session(engine) as db:
    hasil = db.scalars(
        select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
    ).all()
    for m in hasil:
        print(m.kode, "-", m.nama, f"({m.sks} SKS)")
