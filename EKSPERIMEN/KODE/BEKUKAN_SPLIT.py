"""Membekukan pembagian data latih, validasi, dan uji (RENCANA Bagian 8; PROTOKOL 9.1 butir 2).

Aturan:
  1. Sumber data: ULASAN_KORBAN_PENIPUAN_SAMAR_FINAL.jsonl (Play Store dan X), satu-satunya
     berkas sumber anotasi, latih, validasi, dan uji (PROTOKOL 9.1 butir 3).
  2. Satuan pembagian adalah kelompok duplikat (sumber, dup_group). Semua dokumen dalam satu
     kelompok masuk ke bagian yang sama, supaya tidak ada kebocoran antarbagian.
  3. Stratifikasi menurut sumber dan kategori modus (primaryCategory). Kategori dengan
     kurang dari MIN_STRATUM kelompok di satu sumber digabung menjadi LAINNYA.
  4. Proporsi 70/15/15 menurut jumlah dokumen, dengan benih acak tetap.
  5. Leksikon Toleran V3 sudah dibekukan sebelum pembagian ini (PROTOKOL 12.6); sidiknya
     dicatat di keluaran sebagai bukti urutan.

Keluaran:
  KONFIGURASI/SPLIT/SPLIT_V1.json    peta doc_id -> LATIH/VALIDASI/UJI beserta metadata
  KONFIGURASI/SPLIT/SPLIT_V1.sha256  sidik peta

Data uji tidak boleh dibuka, dianalisis, atau dipakai menyetel apa pun sebelum susunan
model dikunci (RENCANA Bagian 8, Aturan bersama; PROTOKOL 12.4).

Pemakaian (dari folder EKSPERIMEN):
  python KODE/BEKUKAN_SPLIT.py
"""

import datetime
import hashlib
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

VERSI = "V1"
BENIH = 20261210
PROPORSI = (("LATIH", 0.70), ("VALIDASI", 0.15), ("UJI", 0.15))
MIN_STRATUM = 20
SUMBER = ("PLAYSTORE", "X")
LEKSIKON = "KONFIGURASI/LEKSIKON/LEKSIKON_TOLERAN_V3.json"


def sha256_berkas(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for blok in iter(lambda: f.read(1 << 20), b""):
            h.update(blok)
    return h.hexdigest()


def main():
    akar = Path(__file__).resolve().parents[1]
    berkas, dok = {}, []
    for src in SUMBER:
        p = akar / "DATA" / src / "KANDIDAT_KORBAN" / "ULASAN_KORBAN_PENIPUAN_SAMAR_FINAL.jsonl"
        berkas[src] = {"path": str(p.relative_to(akar)), "sha256": sha256_berkas(p)}
        for b in open(p, encoding="utf-8"):
            r = json.loads(b)
            dok.append((src, r["doc_id"], r["dup_group"], r["primaryCategory"]))

    # Kelompok duplikat.
    grup = defaultdict(list)
    kategori = {}
    for src, did, g, cat in dok:
        grup[(src, g)].append(did)
        kategori.setdefault((src, g), cat)

    # Strata: sumber x kategori, kategori kecil digabung.
    jumlah_grup = Counter((src, kategori[(src, g)]) for (src, g) in grup)
    def stratum(k):
        src = k[0]
        cat = kategori[k]
        return (src, cat if jumlah_grup[(src, cat)] >= MIN_STRATUM else "LAINNYA")

    strata = defaultdict(list)
    for k in grup:
        strata[stratum(k)].append(k)

    rng = random.Random(BENIH)
    peta = {}
    for s in sorted(strata):
        kel = sorted(strata[s], key=lambda k: (k[0], str(k[1])))
        rng.shuffle(kel)
        total = sum(len(grup[k]) for k in kel)
        batas = []
        kum = 0.0
        for nama, p in PROPORSI:
            kum += p
            batas.append((nama, kum * total))
        terisi = 0
        for k in kel:
            tengah = terisi + len(grup[k]) / 2
            bagian = next(n for n, b in batas if tengah <= b)
            for did in grup[k]:
                peta[did] = bagian
            terisi += len(grup[k])

    # Verifikasi.
    for k, ids in grup.items():
        assert len({peta[d] for d in ids}) == 1, f"kelompok {k} terpecah"
    assert len(peta) == len(dok), "ada dokumen tanpa bagian"

    ringkas = defaultdict(Counter)
    for src, did, g, cat in dok:
        ringkas[src][peta[did]] += 1
    per_stratum = {f"{s[0]}|{s[1]}": dict(Counter(peta[d] for k in strata[s] for d in grup[k])) for s in sorted(strata)}

    isi = json.dumps(sorted(peta.items()), ensure_ascii=False, separators=(",", ":"))
    sidik = hashlib.sha256(isi.encode("utf-8")).hexdigest()
    hasil = {
        "versi": VERSI,
        "status": "BEKU",
        "tanggal_beku": datetime.date.today().isoformat(),
        "benih": BENIH,
        "proporsi": dict(PROPORSI),
        "satuan": "kelompok duplikat (sumber, dup_group)",
        "stratifikasi": f"sumber x primaryCategory; kategori < {MIN_STRATUM} kelompok digabung menjadi LAINNYA",
        "berkas_sumber": berkas,
        "leksikon_beku_sebelumnya": {"path": LEKSIKON, "sha256_berkas": sha256_berkas(akar / LEKSIKON)},
        "jumlah": {src: dict(c) for src, c in ringkas.items()},
        "per_stratum": per_stratum,
        "sha256_peta": sidik,
        "aturan": "Data UJI tidak boleh dibuka atau dipakai menyetel apa pun sebelum susunan model dikunci.",
        "peta": dict(sorted(peta.items())),
    }
    folder = akar / "KONFIGURASI" / "SPLIT"
    folder.mkdir(parents=True, exist_ok=True)
    out = folder / f"SPLIT_{VERSI}.json"
    if out.exists():
        lama = json.loads(out.read_text(encoding="utf-8"))
        if lama.get("sha256_peta") != sidik:
            sys.exit("SPLIT sudah beku dengan isi berbeda. Jangan ditimpa; buat versi baru bila memang perlu.")
    out.write_text(json.dumps(hasil, ensure_ascii=False, indent=1), encoding="utf-8")
    (folder / f"SPLIT_{VERSI}.sha256").write_text(f"{sidik}  peta SPLIT_{VERSI}\n", encoding="utf-8")
    for src, c in ringkas.items():
        print(src, dict(c))
    print("sha256:", sidik)


if __name__ == "__main__":
    main()
