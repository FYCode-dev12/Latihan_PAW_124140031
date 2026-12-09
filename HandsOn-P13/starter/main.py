import os
from typing import Literal
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, ValidationError
import httpx

load_dotenv()
MODE = os.environ.get("LLM_MODE", "tiruan")
BASE_URL = os.environ.get("LLM_BASE_URL", "http://localhost:11434/v1")
MODEL = os.environ.get("LLM_MODEL", "llama3.2")
API_KEY = os.environ.get("LLM_API_KEY", "")
app = FastAPI(title="API Ringkas")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"], allow_methods=["*"], allow_headers=["*"])


class TeksIn(BaseModel):
    teks: str = Field(min_length=50, max_length=4100)


class Ringkasan(BaseModel):
    poin: list[str] = Field(min_length=1, max_length=3)
    kategori: Literal["akademik", "kegiatan", "beasiswa", "lainnya"]


SISTEM = """Kamu meringkas pengumuman kampus untuk mahasiswa.
Balas HANYA JSON: {"poin": [maks 3 kalimat], "kategori": salah satu dari akademik, kegiatan, beasiswa, lainnya}. Jangan menambah fakta."""


async def tanya_llm(sistem: str, isi: str) -> str:
    headers = {"Authorization": f"Bearer {API_KEY}"} if API_KEY else {}
    async with httpx.AsyncClient(timeout=60) as client:
        r = await client.post(
            f"{BASE_URL}/chat/completions",
            headers=headers,
            json={
                "model": MODEL,
                "messages": [
                    {"role": "system", "content": sistem},
                    {"role": "user", "content": isi},
                ],
            },
        )
        r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]


@app.post("/ringkas", response_model=Ringkasan)
async def ringkas(m: TeksIn):
    if MODE == "tiruan":
        return Ringkasan(
            poin=[
                "Ini poin contoh pertama dari mode tiruan.",
                "Ini poin contoh kedua dari mode tiruan.",
            ],
            kategori="lainnya",
        )
    try:
        mentah = await tanya_llm(SISTEM, m.teks)
        bersih = mentah.strip()
        if bersih.startswith("```"):
            bersih = bersih.strip("`")
            if bersih.lower().startswith("json"):
                bersih = bersih[4:].strip()
        return Ringkasan.model_validate_json(bersih)
    except Exception:
        raise HTTPException(status_code=502, detail="Model gagal membalas ringkasan yang valid")
