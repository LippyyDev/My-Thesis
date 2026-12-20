"""Pengatur batch anotasi AI lewat sub-agen per dokumen di aplikasi Antigravity (PROTOKOL 9.3).

Dua perintah:

  siapkan  Membuat satu berkas tugas per dokumen di HASIL/ANOTASI/PILOT/KERJA/.
           Isi berkas = TEMPLAT_PROMPT.txt yang diisi PANDUAN_ANOTASI.md dan satu dokumen.
           Sub-agen cukup diberi perintah membaca satu berkas tugas itu dan menulis JSON
           ke berkas keluaran yang ditentukan.
             python KODE/ANOTASI_BATCH.py siapkan --batch 1

  periksa  Membaca keluaran sub-agen, menjalankan validator V1 sampai V13, menyimpan label
           yang lolos ke HASIL/ANOTASI/PILOT/LABEL/, dan mencatat proses ke LOG_PROSES.jsonl.
           Dokumen yang gagal pada percobaan pertama didaftar untuk diulang sekali; yang gagal
           lagi ditandai GAGAL_FINAL untuk diperiksa manusia dari awal.
             python KODE/ANOTASI_BATCH.py periksa --batch 1 --model "NAMA MODEL"

  gabung   Menggabungkan semua label LOLOS menjadi satu berkas JSON Lines, satu baris per
           dokumen, urut batch lalu urutan dokumen di batch. Dokumen GAGAL_FINAL dan yang
           belum diproses dicatat di berkas ringkasan, tidak dibuang diam-diam. Tidak ada
           analisis isi label.
             python KODE/ANOTASI_BATCH.py gabung

Berkas KERJA tidak di-commit (memuat salinan panduan per dokumen). LABEL dan LOG di-commit.
"""

import argparse
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from VALIDASI_ANOTASI import validasi  # noqa: E402

AKAR = Path(__file__).resolve().parents[1]
REPO = AKAR.parent
PANDUAN = REPO / "DRAF" / "PANDUAN_ANOTASI" / "PANDUAN_ANOTASI.md"
TEMPLAT = AKAR / "KONFIGURASI" / "ANOTASI" / "TEMPLAT_PROMPT.txt"
BATCH = AKAR / "KONFIGURASI" / "SAMPEL" / "BATCH_PILOT"
KELUAR = AKAR / "HASIL" / "ANOTASI" / "PILOT"
TAHAP = "PILOT"


def aman(doc_id):
    return re.sub(r"[^0-9A-Za-z_]", "_", doc_id)


def sha(teks):
    return hashlib.sha256(teks.encode("utf-8")).hexdigest()


def versi_panduan(teks):
    m = re.search(r"\*\*Versi\*\*:\s*(v\d+\.\d+)", teks)
    if not m:
        sys.exit("Versi panduan tidak terbaca di kepala PANDUAN_ANOTASI.md")
    return m.group(1)


def muat_batch(n):
    p = BATCH / f"BATCH_{n:03d}.jsonl"
    if not p.exists():
        sys.exit(f"Batch tidak ada: {p}")
    return [json.loads(b) for b in open(p, encoding="utf-8")]


def status_path(n):
    return KELUAR / "STATUS" / f"BATCH_{n:03d}.json"


def muat_status(n):
    p = status_path(n)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def siapkan(arg):
    panduan = PANDUAN.read_text(encoding="utf-8")
    templat = TEMPLAT.read_text(encoding="utf-8")
    versi = versi_panduan(panduan)
    kerja = KELUAR / "KERJA"
    kerja.mkdir(parents=True, exist_ok=True)
    (KELUAR / "KERJA" / ".gitignore").write_text("*\n", encoding="utf-8")
    status = muat_status(arg.batch)
    tugas = []
    for r in muat_batch(arg.batch):
        st = status.get(r["doc_id"], {})
        if st.get("hasil") in ("LOLOS", "GAGAL_FINAL"):
            continue
        isi = (templat.replace("{PANDUAN}", panduan).replace("{TAHAP}", TAHAP).replace("{VERSI}", versi)
               .replace("{DOC_ID}", r["doc_id"]).replace("{NERTEXT}", r["nerText"]))
        p_in = kerja / f"{aman(r['doc_id'])}.txt"
        p_out = kerja / f"{aman(r['doc_id'])}.json"
        p_in.write_text(isi, encoding="utf-8")
        if p_out.exists():
            p_out.unlink()
        tugas.append({"doc_id": r["doc_id"], "tugas": str(p_in), "keluaran": str(p_out),
                      "percobaan": st.get("percobaan", 0) + 1})
    (kerja / f"BATCH_{arg.batch:03d}_TUGAS.json").write_text(json.dumps(tugas, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"versi panduan {versi} | sha256 panduan {sha(panduan)[:12]} | sha256 templat {sha(templat)[:12]}")
    print(f"{len(tugas)} tugas siap di {kerja}")
    for t in tugas:
        print(f"{t['doc_id']}\t{t['tugas']}\t{t['keluaran']}")


def baca_json(p):
    teks = Path(p).read_text(encoding="utf-8").strip()
    teks = re.sub(r"^```(?:json)?\s*|\s*```$", "", teks)
    return json.loads(teks)


def periksa(arg):
    panduan = PANDUAN.read_text(encoding="utf-8")
    templat = TEMPLAT.read_text(encoding="utf-8")
    versi = versi_panduan(panduan)
    batch = {r["doc_id"]: r for r in muat_batch(arg.batch)}
    tugas = json.loads((KELUAR / "KERJA" / f"BATCH_{arg.batch:03d}_TUGAS.json").read_text(encoding="utf-8"))
    status = muat_status(arg.batch)
    (KELUAR / "LABEL").mkdir(parents=True, exist_ok=True)
    status_path(arg.batch).parent.mkdir(parents=True, exist_ok=True)
    ulang, ringkas = [], {"LOLOS": 0, "ULANG": 0, "GAGAL_FINAL": 0}
    with open(KELUAR / "LOG_PROSES.jsonl", "a", encoding="utf-8") as log:
        for t in tugas:
            did, n = t["doc_id"], t["percobaan"]
            try:
                hasil = baca_json(t["keluaran"])
                gagal, warn = validasi(hasil, batch[did]["nerText"], did, TAHAP, versi)
            except FileNotFoundError:
                gagal, warn, hasil = ["keluaran sub-agen tidak ada"], [], None
            except json.JSONDecodeError as e:
                gagal, warn, hasil = [f"V1: JSON tidak valid ({e.msg})"], [], None
            if not gagal:
                keputusan = "LOLOS"
                (KELUAR / "LABEL" / f"{aman(did)}.json").write_text(
                    json.dumps({**hasil, "peringatan_validator": warn}, ensure_ascii=False, indent=1), encoding="utf-8")
            elif n < 2:
                keputusan = "ULANG"
                ulang.append(did)
            else:
                keputusan = "GAGAL_FINAL"
            ringkas[keputusan] += 1
            status[did] = {"percobaan": n, "hasil": keputusan}
            log.write(json.dumps({
                "waktu": datetime.datetime.now().isoformat(timespec="seconds"), "batch": arg.batch, "doc_id": did,
                "percobaan": n, "hasil": keputusan, "model": arg.model, "antarmuka": arg.antarmuka,
                "tahap": TAHAP, "versi_panduan": versi, "sha256_panduan": sha(panduan), "sha256_templat": sha(templat),
                "gagal": gagal, "peringatan": warn,
            }, ensure_ascii=False) + "\n")
    status_path(arg.batch).write_text(json.dumps(status, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"batch {arg.batch:03d}: {ringkas}")
    if ulang:
        print("Ulangi sekali dengan: python KODE/ANOTASI_BATCH.py siapkan --batch", arg.batch)
        for d in ulang:
            print("  ULANG", d)


def gabung(arg):
    berkas = sorted(BATCH.glob("BATCH_*.jsonl"))
    versi = versi_panduan(PANDUAN.read_text(encoding="utf-8"))
    nama = f"PILOT_LABEL_{versi.upper().replace('.', '_')}.jsonl"
    keluar = KELUAR / nama
    ringkas = {"LOLOS": 0, "GAGAL_FINAL": [], "BELUM_DIPROSES": []}
    with open(keluar, "w", encoding="utf-8") as f:
        for b in berkas:
            n = int(b.stem.split("_")[1])
            status = muat_status(n)
            for r in muat_batch(n):
                did = r["doc_id"]
                hasil = status.get(did, {}).get("hasil")
                lab = KELUAR / "LABEL" / f"{aman(did)}.json"
                if hasil == "LOLOS" and lab.exists():
                    isi = json.loads(lab.read_text(encoding="utf-8"))
                    f.write(json.dumps({"batch": n, **isi}, ensure_ascii=False) + "\n")
                    ringkas["LOLOS"] += 1
                elif hasil == "GAGAL_FINAL":
                    ringkas["GAGAL_FINAL"].append(did)
                else:
                    ringkas["BELUM_DIPROSES"].append(did)
    (KELUAR / "RINGKASAN_GABUNG.json").write_text(json.dumps({
        "waktu": datetime.datetime.now().isoformat(timespec="seconds"), "berkas": nama, "versi_panduan": versi,
        "jumlah_lolos": ringkas["LOLOS"], "jumlah_gagal_final": len(ringkas["GAGAL_FINAL"]),
        "jumlah_belum_diproses": len(ringkas["BELUM_DIPROSES"]), "sha256_berkas": sha(keluar.read_text(encoding="utf-8")),
        "gagal_final": ringkas["GAGAL_FINAL"], "belum_diproses": ringkas["BELUM_DIPROSES"],
    }, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{nama}: {ringkas['LOLOS']} lolos, {len(ringkas['GAGAL_FINAL'])} gagal final, "
          f"{len(ringkas['BELUM_DIPROSES'])} belum diproses")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="perintah", required=True)
    s1 = sub.add_parser("siapkan"); s1.add_argument("--batch", type=int, required=True)
    s2 = sub.add_parser("periksa"); s2.add_argument("--batch", type=int, required=True)
    s2.add_argument("--model", required=True, help="Nama model persis seperti tampil di pemilih model")
    s2.add_argument("--antarmuka", default="Aplikasi Antigravity, sub-agen ANOTATOR_NER per dokumen",
                    help="Antarmuka yang dipakai, dicatat ke LOG_PROSES.jsonl")
    sub.add_parser("gabung")
    arg = ap.parse_args()
    {"siapkan": siapkan, "periksa": periksa, "gabung": gabung}[arg.perintah](arg)


if __name__ == "__main__":
    main()
