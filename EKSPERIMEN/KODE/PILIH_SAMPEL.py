"""Memilih sampel uji definisi OBJEK dan menyusun urutan pilot (PROTOKOL 9.1 butir 6, 9.2).

Aturan:
  1. Hanya dokumen perwakilan kelompok duplikat (is_dup_rep True) yang dipakai (PANDUAN 2.8).
  2. Data UJI pada SPLIT_V1 tidak pernah diambil.
  3. Sampel OBJEK: 30 dokumen dari LATIH (15 Play Store, 15 X) yang memuat kata beli, pesan,
     jual, atau tawar. Sampel ini dikeluarkan dari pilot.
  4. Urutan pilot: semua dokumen LATIH dan VALIDASI sisanya, diurutkan acak berstrata
     (sumber x primaryCategory) dengan sumber berselang-seling, sehingga potongan awal
     sepanjang N berapa pun berisi kira-kira separuh Play Store dan separuh X, dengan
     sebaran kategori sebanding. Ukuran pilot cukup diambil dari atas.
  5. Batch: N dokumen teratas dipecah menjadi berkas batch berisi doc_id dan nerText.

Keluaran:
  KONFIGURASI/SAMPEL/SAMPEL_OBJEK_30.jsonl
  KONFIGURASI/SAMPEL/URUTAN_PILOT_V1.json
  KONFIGURASI/SAMPEL/BATCH_PILOT/BATCH_001.jsonl ... (untuk N dan ukuran batch yang dipilih)

Pemakaian (dari folder EKSPERIMEN):
  python KODE/PILIH_SAMPEL.py --n-pilot 1000 --ukuran-batch 25
"""

import argparse
import hashlib
import json
import random
import re
from collections import defaultdict
from pathlib import Path

BENIH = 20261211
SUMBER = ("PLAYSTORE", "X")
KATA_OBJEK = re.compile(r"\b(beli|membeli|dibeli|pesan|memesan|dipesan|jual|menjual|dijual|jualan|tawar|menawarkan|ditawari)\b", re.I)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-pilot", type=int, default=1000)
    ap.add_argument("--ukuran-batch", type=int, default=25)
    arg = ap.parse_args()
    akar = Path(__file__).resolve().parents[1]
    split = json.loads((akar / "KONFIGURASI/SPLIT/SPLIT_V1.json").read_text(encoding="utf-8"))
    peta = split["peta"]

    dok = {}
    for src in SUMBER:
        for b in open(akar / "DATA" / src / "KANDIDAT_KORBAN" / "ULASAN_KORBAN_PENIPUAN_SAMAR_FINAL.jsonl", encoding="utf-8"):
            r = json.loads(b)
            if r["is_dup_rep"] and peta[r["doc_id"]] != "UJI":
                dok[r["doc_id"]] = {"sumber": src, "doc_id": r["doc_id"], "nerText": r["nerText"],
                                    "kategori": r["primaryCategory"], "bagian": peta[r["doc_id"]]}

    rng = random.Random(BENIH)

    # 1. Sampel OBJEK dari LATIH.
    objek = []
    for src in SUMBER:
        calon = sorted(d for d, v in dok.items() if v["sumber"] == src and v["bagian"] == "LATIH" and KATA_OBJEK.search(v["nerText"]))
        objek += rng.sample(calon, 15)
    objek_set = set(objek)

    # 2. Urutan pilot berstrata.
    per_sumber = {}
    for src in SUMBER:
        strata = defaultdict(list)
        for d in sorted(dok):
            v = dok[d]
            if v["sumber"] == src and d not in objek_set:
                strata[v["kategori"]].append(d)
        kunci = []
        for cat in sorted(strata):
            daftar = strata[cat]
            rng.shuffle(daftar)
            n = len(daftar)
            kunci += [((i + rng.random()) / n, d) for i, d in enumerate(daftar)]
        per_sumber[src] = [d for _, d in sorted(kunci)]
    urutan = []
    for i in range(max(len(v) for v in per_sumber.values())):
        for src in SUMBER:
            if i < len(per_sumber[src]):
                urutan.append(per_sumber[src][i])

    folder = akar / "KONFIGURASI" / "SAMPEL"
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / "SAMPEL_OBJEK_30.jsonl", "w", encoding="utf-8") as f:
        for d in objek:
            f.write(json.dumps({"doc_id": d, "nerText": dok[d]["nerText"]}, ensure_ascii=False) + "\n")
    sidik = hashlib.sha256(json.dumps(urutan).encode()).hexdigest()
    (folder / "URUTAN_PILOT_V1.json").write_text(json.dumps({
        "versi": "V1", "benih": BENIH, "split": "SPLIT_V1", "sha256_split": split["sha256_peta"],
        "aturan": "Ambil N teratas sebagai pilot. Tidak memuat data UJI, duplikat bukan perwakilan, atau sampel OBJEK.",
        "jumlah_calon": len(urutan), "sha256_urutan": sidik, "urutan": urutan,
    }, ensure_ascii=False, indent=1), encoding="utf-8")

    pilot = urutan[: arg.n_pilot]
    bf = folder / "BATCH_PILOT"
    bf.mkdir(exist_ok=True)
    for lama in bf.glob("BATCH_*.jsonl"):
        lama.unlink()
    for i in range(0, len(pilot), arg.ukuran_batch):
        with open(bf / f"BATCH_{i // arg.ukuran_batch + 1:03d}.jsonl", "w", encoding="utf-8") as f:
            for d in pilot[i: i + arg.ukuran_batch]:
                f.write(json.dumps({"doc_id": d, "nerText": dok[d]["nerText"]}, ensure_ascii=False) + "\n")

    hit = defaultdict(int)
    for d in pilot:
        hit[(dok[d]["sumber"], dok[d]["bagian"])] += 1
    print("OBJEK 30:", sum(1 for d in objek if dok[d]["sumber"] == "PLAYSTORE"), "Play Store,",
          sum(1 for d in objek if dok[d]["sumber"] == "X"), "X")
    print("calon pilot:", len(urutan), "| pilot N =", len(pilot), dict(hit))
    print("batch:", len(list(bf.glob('BATCH_*.jsonl'))), "| sha256 urutan:", sidik)


if __name__ == "__main__":
    main()
