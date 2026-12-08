from sqlalchemy.orm import Session

from database import engine
from models import Matkul

with Session(engine) as db:
    db.add(Matkul(kode="IF25-22077", nama="Sistem Informasi", sks=3))
    db.commit()
    print("tersimpan")
