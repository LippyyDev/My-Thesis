"""Menjalankan anotasi satu batch lewat Gemini API (opsi B, PROTOKOL 9.3).

Skrip ini hanya mengganti peran sub-agen. Berkas tugas tetap dibuat oleh
ANOTASI_BATCH.py siapkan, dan hasil tetap diperiksa oleh ANOTASI_BATCH.py periksa.
Satu panggilan API untuk satu dokumen, tanpa riwayat percakapan, sehingga dokumen
tidak saling memengaruhi.

Persiapan sekali:
    pip install google-genai
    set GEMINI_API_KEY=...        (Windows)   atau   export GEMINI_API_KEY=...

Per batch:
    python KODE/ANOTASI_BATCH.py siapkan --batch 1
    python KODE/ANOTASI_GEMINI_API.py --batch 1 --model gemini-x-y
    python KODE/ANOTASI_BATCH.py periksa --batch 1 --model gemini-x-y --antarmuka "Gemini API, suhu 0, satu panggilan per dokumen"

Uji alur tanpa memanggil API (menulis JSON kosong yang sah):
    python KODE/ANOTASI_GEMINI_API.py --batch 1 --model UJI --kering

Kunci API tidak pernah ditulis ke berkas mana pun.
"""

import argparse
import json
import os
import sys
import time
from pathlib import Path

AKAR = Path(__file__).resolve().parents[1]
KERJA = AKAR / "HASIL" / "ANOTASI" / "PILOT" / "KERJA"


def panggil(client, model, teks, suhu, coba=3):
    from google.genai import types
    konfig = types.GenerateContentConfig(temperature=suhu, response_mime_type="application/json")
    for i in range(coba):
        try:
            r = client.models.generate_content(model=model, contents=teks, config=konfig)
            return r.text, getattr(r, "model_version", None)
        except Exception as e:  # galat jaringan atau kuota, bukan kegagalan anotasi
            if i == coba - 1:
                raise
            tunggu = 10 * (i + 1)
            print(f"  galat API ({type(e).__name__}), coba lagi dalam {tunggu} detik", file=sys.stderr)
            time.sleep(tunggu)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--batch", type=int, required=True)
    ap.add_argument("--model", required=True, help="ID model Gemini persis, misalnya dari daftar model di AI Studio")
    ap.add_argument("--suhu", type=float, default=0.0)
    ap.add_argument("--jeda", type=float, default=1.0, help="Jeda antar panggilan (detik)")
    ap.add_argument("--kering", action="store_true", help="Uji alur tanpa memanggil API")
    arg = ap.parse_args()

    p_tugas = KERJA / f"BATCH_{arg.batch:03d}_TUGAS.json"
    if not p_tugas.exists():
        sys.exit(f"{p_tugas} tidak ada. Jalankan dulu: python KODE/ANOTASI_BATCH.py siapkan --batch {arg.batch}")
    tugas = json.loads(p_tugas.read_text(encoding="utf-8"))

    client = None
    if not arg.kering:
        if not os.environ.get("GEMINI_API_KEY"):
            sys.exit("GEMINI_API_KEY belum diatur.")
        from google import genai
        client = genai.Client()

    versi_terpakai = set()
    for i, t in enumerate(tugas, 1):
        teks = Path(t["tugas"]).read_text(encoding="utf-8")
        if arg.kering:
            versi = "v" + teks.split("versi_panduan: v", 1)[1].split()[0]
            hasil = json.dumps({"doc_id": t["doc_id"], "versi_panduan": versi, "tahap": "PILOT",
                                "entitas": [], "penanda_dokumen": [], "catatan": None})
            mv = "KERING"
        else:
            try:
                hasil, mv = panggil(client, arg.model, teks, arg.suhu)
            except Exception as e:
                print(f"[{i}/{len(tugas)}] {t['doc_id']}: gagal dipanggil ({type(e).__name__}); "
                      f"tidak ada keluaran, akan tercatat gagal oleh periksa")
                continue
        Path(t["keluaran"]).write_text(hasil or "", encoding="utf-8")
        versi_terpakai.add(mv)
        print(f"[{i}/{len(tugas)}] {t['doc_id']}: selesai")
        if not arg.kering:
            time.sleep(arg.jeda)

    print(f"Versi model yang dilaporkan API: {sorted(map(str, versi_terpakai))}")
    if len(versi_terpakai) > 1:
        print("PERINGATAN: lebih dari satu versi model dalam satu batch. Berhenti dan laporkan.")


if __name__ == "__main__":
    main()
