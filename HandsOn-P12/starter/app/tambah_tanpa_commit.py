from sqlalchemy.orm import Session

from database import engine
from models import Matkul

with Session(engine) as db:
    db.add(Matkul(kode="IF25-22076", nama="Interaksi Manusia Komputer", sks=3))
    print("selesai tanpa commit")
