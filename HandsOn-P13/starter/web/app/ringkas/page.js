"use client";
import { useRef, useState } from "react";

export default function Ringkas() {
  const [teks, setTeks] = useState("");
  const [memuat, setMemuat] = useState(false);
  const [galat, setGalat] = useState("");
  const [hasil, setHasil] = useState(null);
  const kontrolRef = useRef(null);

  async function kirim() {
    setGalat("");
    setHasil(null);
    setMemuat(true);
    const kontrol = new AbortController();
    kontrolRef.current = kontrol;
    try {
      const r = await fetch("http://localhost:8000/ringkas", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ teks }),
        signal: kontrol.signal,
      });
      if (r.status === 502) throw new Error("Model AI gagal menjawab (502). Coba lagi sebentar lagi.");
      if (r.status === 422) throw new Error("Teks harus 50 sampai 4100 karakter.");
      if (!r.ok) throw new Error("Server membalas " + r.status + ".");
      setHasil(await r.json());
    } catch (e) {
      if (e.name === "AbortError") {
        setGalat("Permintaan dibatalkan.");
      } else if (
        e.message.startsWith("Model") ||
        e.message.startsWith("Teks") ||
        e.message.startsWith("Server")
      ) {
        setGalat(e.message);
      } else {
        setGalat("Tidak dapat menghubungi server. Pastikan FastAPI berjalan, lalu coba lagi.");
      }
    } finally {
      setMemuat(false);
    }
  }

  function batal() {
    if (kontrolRef.current) kontrolRef.current.abort();
  }

  function ubahPoin(i, nilai) {
    setHasil((h) => ({ ...h, poin: h.poin.map((p, j) => (j === i ? nilai : p)) }));
  }

  return (
    <main style={{ maxWidth: 720, margin: "2rem auto", fontFamily: "sans-serif", padding: "0 1rem" }}>
      <h1>Ringkas pengumuman</h1>
      <textarea
        value={teks}
        onChange={(e) => setTeks(e.target.value)}
        rows={10}
        style={{ width: "100%" }}
        placeholder="Tempel teks pengumuman di sini (50 sampai 4100 karakter)"
      />
      <div style={{ display: "flex", gap: 8, marginTop: 8 }}>
        <button onClick={kirim} disabled={memuat || teks.length < 50}>
          Ringkas
        </button>
        {memuat && <button onClick={batal}>Batalkan</button>}
      </div>
      {memuat && <p>Meringkas... biasanya sekitar 5 sampai 15 detik.</p>}
      {galat && (
        <p role="alert" style={{ color: "crimson" }}>
          {galat}
        </p>
      )}
      {hasil && (
        <section style={{ marginTop: 16, border: "1px solid #ccc", padding: 12 }}>
          <p>
            <strong>Dibuat AI</strong> - periksa dan sunting sebelum dipakai. Kategori: {hasil.kategori}
          </p>
          {hasil.poin.map((p, i) => (
            <textarea
              key={i}
              value={p}
              onChange={(e) => ubahPoin(i, e.target.value)}
              rows={2}
              style={{ width: "100%", marginBottom: 8 }}
            />
          ))}
        </section>
      )}
    </main>
  );
}
