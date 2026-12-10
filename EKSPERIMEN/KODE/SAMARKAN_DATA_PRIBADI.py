"""Penyamaran data pribadi pada dokumen kandidat (Protokol Anotasi 9.1 butir 3).

Tahap 1 (otomatis): nomor telepon dan deret angka panjang (kemungkinan rekening)
di kolom nerText diganti angka lain dengan format setara. Panjang teks, spasi,
tanda hubung, dan awalan +62/62/0 8 dipertahankan, sehingga posisi karakter
lain dalam dokumen tidak bergeser.

Tahap 2 (manual): kandidat nama orang setelah kata pengantar (atas nama, a.n.,
a/n, nama:) hanya dikumpulkan ke berkas tinjauan lokal. Nama TIDAK diganti
otomatis, karena frasa seperti "atas nama CS bank BNI" adalah persona pelaku,
bukan nama asli.

Penggantian bersifat deterministik: nomor yang sama selalu menjadi pengganti yang
sama (HMAC-SHA256 dengan kunci rahasia). Kunci dibaca dari variabel lingkungan
SAMAR_KUNCI. Kunci tidak boleh disimpan di repo. Tanpa kunci yang sama, hasil
tidak dapat diulang persis, tetapi tetap aman.

Keluaran:
  DATA/{SUMBER}/KANDIDAT_KORBAN/ULASAN_KORBAN_PENIPUAN_SAMAR.jsonl   aman di-commit
  HASIL/SAMAR_LOG.json                                              aman di-commit (tanpa nilai asli)
  PRIBADI_LOKAL/TINJAUAN_SAMAR.csv                                  JANGAN di-commit (memuat nilai asli)

Pemakaian (dari folder EKSPERIMEN, atau di Colab dengan !python):
  export SAMAR_KUNCI='isi-kunci-rahasia-anda'
  python KODE/SAMARKAN_DATA_PRIBADI.py
"""

import argparse
import csv
import datetime
import hashlib
import hmac
import json
import os
import re
import secrets
import sys
from pathlib import Path

VERSI = "1.0"
SUMBER = ("PLAYSTORE", "X")

# Pola mengikuti AUDIT_PANDUAN_DATA.py agar hitungan audit dan penyamaran sebanding.
POLA_ANGKA = [
    ("TELEPON", re.compile(r"(?<!\d)(?:\+62|62|0)\s?8\d{2}[\s\-]?\d{3,4}[\s\-]?\d{3,5}(?!\d)")),
    ("ANGKA_TERPISAH", re.compile(r"(?<!\d)\d{3,4}[\s\-]\d{3,4}[\s\-]\d{3,5}(?!\d)")),
    ("ANGKA_PANJANG", re.compile(r"(?<!\d)\d{9,}(?!\d)")),
]

# Pengecualian: deret angka yang jelas nominal uang (Rp di depan atau satuan di belakang).
DEPAN_NOMINAL = re.compile(r"(?:rp\.?|idr)\s?$", re.I)
# Catatan: "an" sengaja tidak dimasukkan, karena "an" setelah nomor berarti "atas nama".
BELAKANG_NOMINAL = re.compile(r"^\s?(?:rb|ribu|jt|juta|k)\b", re.I)

# Kandidat nama setelah kata pengantar (termasuk "an" tepat setelah nomor), sampai 4 kata alfabet.
POLA_NAMA = re.compile(
    r"(?:\batas\s+nama|\ba\s?\.\s?n\.?|\ba/n|\bnama\s*:|(?<=\d)\s+an\b)\s*([A-Za-z][A-Za-z']*(?:\s+[A-Za-z][A-Za-z']*){0,3})",
    re.I,
)


def kunci_rahasia():
    k = os.environ.get("SAMAR_KUNCI")
    if k:
        return k.encode("utf-8"), False
    print("PERINGATAN: SAMAR_KUNCI tidak diisi. Kunci acak dipakai, hasil tidak bisa diulang persis.", file=sys.stderr)
    return secrets.token_bytes(32), True


def ganti_angka(nilai, kunci):
    """Ganti setiap digit dengan digit pseudoacak; pemisah dan awalan dipertahankan."""
    digit_asli = re.sub(r"\D", "", nilai)
    aliran = hmac.new(kunci, digit_asli.encode("utf-8"), hashlib.sha256).digest()
    # Perpanjang aliran bila nomor sangat panjang.
    while len(aliran) < len(digit_asli):
        aliran += hmac.new(kunci, aliran, hashlib.sha256).digest()

    # Bagian yang dipertahankan: awalan negara/0 dan angka 8 penanda seluler.
    m = re.match(r"^(\+62|62|0)(\s?)8", nilai)
    jaga = m.end() if m else 0

    keluar, i = [], 0
    for pos, ch in enumerate(nilai):
        if ch.isdigit():
            if pos < jaga:
                keluar.append(ch)
            else:
                keluar.append(str(aliran[i] % 10))
            i += 1
        else:
            keluar.append(ch)
    hasil = "".join(keluar)
    if hasil == nilai:  # sangat jarang; geser satu digit terakhir
        hasil = hasil[:-1] + str((int(hasil[-1]) + 1) % 10)
    return hasil


def cari_rentang(teks):
    """Kumpulkan rentang angka pribadi, gabungkan yang tumpang tindih, ambil yang terpanjang."""
    kandidat, lewati = [], []
    for kategori, rx in POLA_ANGKA:
        for m in rx.finditer(teks):
            a, b = m.span()
            depan, belakang = teks[max(0, a - 5):a], teks[b:b + 6]
            if kategori != "TELEPON" and (DEPAN_NOMINAL.search(depan) or BELAKANG_NOMINAL.search(belakang)):
                lewati.append((a, b, kategori))
                continue
            kandidat.append((a, b, kategori))
    kandidat.sort(key=lambda x: (x[0], -(x[1] - x[0])))
    terpilih = []
    for a, b, k in kandidat:
        if terpilih and a < terpilih[-1][1]:
            pa, pb, pk = terpilih[-1]
            if b > pb:
                terpilih[-1] = (pa, b, pk)
            continue
        terpilih.append((a, b, k))
    return terpilih, lewati


def konteks(teks, a, b, lebar=30):
    return teks[max(0, a - lebar):a] + "[[" + teks[a:b] + "]]" + teks[b:b + lebar]


def proses(akar, kunci):
    log = {
        "versi_skrip": VERSI,
        "waktu": datetime.datetime.now().isoformat(timespec="seconds"),
        "sidik_kunci": hashlib.sha256(kunci).hexdigest()[:12],
        "sumber": {},
    }
    tinjauan = []
    for src in SUMBER:
        masuk = akar / "DATA" / src / "KANDIDAT_KORBAN" / "ULASAN_KORBAN_PENIPUAN.jsonl"
        keluar = masuk.with_name("ULASAN_KORBAN_PENIPUAN_SAMAR.jsonl")
        if not masuk.exists():
            print(f"Lewati {src}: {masuk} tidak ada", file=sys.stderr)
            continue
        st = {"dokumen": 0, "dokumen_disamarkan": 0, "rentang": {}, "dilewati_nominal": 0,
              "kandidat_nama": 0, "sisa_setelah_samar": 0}
        with open(masuk, encoding="utf-8") as fi, open(keluar, "w", encoding="utf-8") as fo:
            for baris in fi:
                r = json.loads(baris)
                teks = r["nerText"]
                rentang, lewati = cari_rentang(teks)
                st["dokumen"] += 1
                st["dilewati_nominal"] += len(lewati)
                baru = list(teks)
                for a, b, k in rentang:
                    asli = teks[a:b]
                    pengganti = ganti_angka(asli, kunci)
                    assert len(pengganti) == len(asli)
                    baru[a:b] = list(pengganti)
                    st["rentang"][k] = st["rentang"].get(k, 0) + 1
                    tinjauan.append([src, r["doc_id"], "ANGKA_" + k, a, b, asli, pengganti,
                                     konteks(teks, a, b), "OTOMATIS"])
                for a, b, k in lewati:
                    tinjauan.append([src, r["doc_id"], "DILEWATI_NOMINAL_" + k, a, b, teks[a:b], "",
                                     konteks(teks, a, b), "PERIKSA"])
                teks_baru = "".join(baru)
                assert len(teks_baru) == len(teks)
                if rentang:
                    st["dokumen_disamarkan"] += 1
                # Verifikasi: tidak boleh ada nomor asli yang tersisa.
                sisa, _ = cari_rentang(teks_baru)
                for a, b, _k in sisa:
                    if teks_baru[a:b] == teks[a:b]:
                        st["sisa_setelah_samar"] += 1
                for m in POLA_NAMA.finditer(teks_baru):
                    st["kandidat_nama"] += 1
                    tinjauan.append([src, r["doc_id"], "KANDIDAT_NAMA", m.start(1), m.end(1), m.group(1), "",
                                     konteks(teks_baru, m.start(1), m.end(1)), "PERIKSA"])
                r["nerText"] = teks_baru
                r["samar_versi"] = VERSI
                fo.write(json.dumps(r, ensure_ascii=False) + "\n")
        log["sumber"][src] = st
        print(f"{src}: {st}")

    hasil = akar / "HASIL"
    hasil.mkdir(exist_ok=True)
    (hasil / "SAMAR_LOG.json").write_text(json.dumps(log, ensure_ascii=False, indent=2), encoding="utf-8")

    lokal = akar / "PRIBADI_LOKAL"
    lokal.mkdir(exist_ok=True)
    (lokal / ".gitignore").write_text("*\n", encoding="utf-8")
    with open(lokal / "TINJAUAN_SAMAR.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["sumber", "doc_id", "jenis", "mulai", "akhir", "asli", "pengganti", "konteks_asli", "status"])
        w.writerows(tinjauan)
    print(f"Log: {hasil / 'SAMAR_LOG.json'}")
    print(f"Tinjauan lokal (JANGAN di-commit): {lokal / 'TINJAUAN_SAMAR.csv'}")
    return log


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--akar", default=str(Path(__file__).resolve().parents[1]),
                    help="Folder EKSPERIMEN (bawaan: induk folder KODE)")
    arg = ap.parse_args()
    kunci, acak = kunci_rahasia()
    log = proses(Path(arg.akar), kunci)
    gagal = sum(s["sisa_setelah_samar"] for s in log["sumber"].values())
    if gagal:
        print(f"GAGAL: {gagal} nomor asli masih tersisa", file=sys.stderr)
        sys.exit(1)
    if acak:
        print("Ingat: jalankan ulang dengan SAMAR_KUNCI tetap sebelum hasil dipakai untuk anotasi.")


if __name__ == "__main__":
    main()
