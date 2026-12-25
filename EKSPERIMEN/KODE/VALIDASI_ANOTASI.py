"""Validator keluaran anotator AI (PANDUAN_ANOTASI Bagian 8.3, pemeriksaan V1 sampai V13).

Fungsi utama: validasi(keluaran, ner_text, doc_id, tahap, versi) -> (gagal, peringatan)
  keluaran : dict hasil json.loads dari jawaban anotator
  gagal    : daftar pesan; tidak kosong berarti keluaran ditolak
  peringatan: daftar pesan; tidak menolak, tetapi dicatat untuk pemeriksa manusia

Dijalankan langsung untuk uji mandiri pada contoh PANDUAN 8.1:
  python KODE/VALIDASI_ANOTASI.py --uji
"""

import argparse
import json
import re
import sys

TIPE = {"PELAKU", "NOMINAL", "PLATFORM", "MODUS", "OBJEK"}
VARIAN = {"BAKU", "SINGKATAN", "SPASI", "SALAH_KETIK", "LAINNYA"}
PENANDA_ENTITAS = {"RAGU_ADA", "RAGU_BATAS", "RAGU_TIPE", "TUMPANG_LAIN", "SAMA_RENTANG", "DI_LUAR_ATURAN"}
PENANDA_DOKUMEN = {"DI_LUAR_ATURAN", "TIDAK_JELAS", "DATA_PRIBADI_TERLIHAT"}
BIDANG_ENTITAS = ("id", "tipe", "mulai", "akhir", "teks", "varian", "kanonik", "penanda", "alasan")
BIDANG_DOKUMEN = ("doc_id", "versi_panduan", "tahap", "entitas")
POLA_IZIN = {("PELAKU", "PLATFORM"), ("MODUS", "NOMINAL")}  # (luar, dalam)
# Lampiran A.1 dan A.3 PANDUAN.
ISYARAT = {"ngaku", "ngaku2", "mengaku", "mengatasnamakan", "berkedok", "kedok", "dalih", "modus", "katanya"}
TERLALU_UMUM = {"orang", "seseorang", "pihak", "dia", "ia", "mereka", "kamu", "anda", "orang itu", "pihak tersebut"}
AWALAN_PLATFORM = ("di", "ke", "dr")


def _alnum(c):
    return c.isalnum()


def _tepi_sah(teks):
    """V4: tidak diawali/diakhiri spasi atau tanda baca, kecuali pengecualian PANDUAN 2.2."""
    if teks != teks.strip():
        return False
    awal, akhir = teks[0], teks[-1]
    awal_ok = _alnum(awal) or awal in "@$¥€£+#["
    # Titik di akhir hanya sah sebagai bagian singkatan bertitik (misalnya "a.n.").
    akhir_ok = _alnum(akhir) or akhir in "]_" or (akhir == "." and re.search(r"(^|\W)\w\.\w\.$", teks) is not None)
    return awal_ok and akhir_ok


def _batas_kata(ner, e):
    """V5: tepi di batas kata, kecuali PLATFORM dengan awalan di-/ke-/dr- yang menempel."""
    m, a = e["mulai"], e["akhir"]
    kiri_ok = m == 0 or not _alnum(ner[m - 1])
    if not kiri_ok and e["tipe"] == "PLATFORM":
        for aw in AWALAN_PLATFORM:
            s = m - len(aw)
            if s >= 0 and ner[s:m].lower() == aw and (s == 0 or not _alnum(ner[s - 1])):
                kiri_ok = True
    kanan_ok = a == len(ner) or not _alnum(ner[a])
    return kiri_ok and kanan_ok


def validasi(keluaran, ner_text, doc_id, tahap, versi):
    gagal, warn = [], []
    produksi = tahap == "PRODUKSI"

    # V1
    if not isinstance(keluaran, dict):
        return ["V1: keluaran bukan objek JSON"], warn
    for b in BIDANG_DOKUMEN:
        if b not in keluaran:
            gagal.append(f"V1: bidang dokumen '{b}' tidak ada")
    if gagal:
        return gagal, warn
    if keluaran["doc_id"] != doc_id:
        gagal.append(f"V1: doc_id {keluaran['doc_id']!r} tidak sama dengan masukan {doc_id!r}")
    if keluaran["versi_panduan"] != versi:
        gagal.append(f"V1: versi_panduan {keluaran['versi_panduan']!r} seharusnya {versi!r}")
    if keluaran["tahap"] != tahap:
        gagal.append(f"V1: tahap {keluaran['tahap']!r} seharusnya {tahap!r}")
    for p in keluaran.get("penanda_dokumen") or []:
        if p not in PENANDA_DOKUMEN:
            gagal.append(f"V1: penanda_dokumen tidak dikenal {p!r}")
    ent = keluaran["entitas"]
    if not isinstance(ent, list):
        return gagal + ["V1: 'entitas' bukan daftar"], warn

    sah = []
    ids = set()
    for i, e in enumerate(ent):
        tag = f"e[{i}]"
        if not isinstance(e, dict) or any(b not in e for b in BIDANG_ENTITAS):
            gagal.append(f"V1: {tag} bidang wajib tidak lengkap")
            continue
        tag = f"{e['id']}"
        if e["id"] in ids:
            gagal.append(f"V1: id ganda {e['id']!r}")
        ids.add(e["id"])
        # V3
        if e["tipe"] not in TIPE:
            gagal.append(f"V3: {tag} tipe tidak dikenal {e['tipe']!r}")
            continue
        # V2
        m, a = e["mulai"], e["akhir"]
        if not (isinstance(m, int) and isinstance(a, int) and 0 <= m < a <= len(ner_text)):
            gagal.append(f"V2: {tag} posisi tidak sah ({m}, {a})")
            continue
        if ner_text[m:a] != e["teks"]:
            gagal.append(f"V2: {tag} teks {e['teks']!r} tidak sama dengan potongan {ner_text[m:a]!r}")
            continue
        # V4
        if not _tepi_sah(e["teks"]):
            gagal.append(f"V4: {tag} diawali atau diakhiri spasi/tanda baca: {e['teks']!r}")
        # V5
        if not _batas_kata(ner_text, e):
            gagal.append(f"V5: {tag} tepi tidak di batas kata: {e['teks']!r}")
        # V9
        if e["tipe"] == "PLATFORM":
            if e["varian"] not in VARIAN or not e["kanonik"]:
                gagal.append(f"V9: {tag} PLATFORM wajib punya varian sah dan kanonik")
        elif e["varian"] is not None or e["kanonik"] is not None:
            gagal.append(f"V9: {tag} varian dan kanonik harus null untuk {e['tipe']}")
        # V10
        pen = e["penanda"] or []
        for p in pen:
            if p not in PENANDA_ENTITAS:
                gagal.append(f"V10: {tag} penanda tidak dikenal {p!r}")
        if pen and not (e["alasan"] and str(e["alasan"]).strip()):
            gagal.append(f"V10: {tag} penanda terisi tetapi alasan kosong")
        if e["alasan"] and re.search(r"\d{9,}|\d{3,4}[\s\-]\d{3,4}[\s\-]\d{3,5}", str(e["alasan"])):
            gagal.append(f"V10: {tag} alasan memuat nomor telepon atau rekening")
        # V11
        if e["tipe"] == "MODUS" and len(e["teks"].split()) > 8:
            (gagal if produksi else warn).append(f"V11: {tag} MODUS lebih dari 8 kata")
        # V12
        if e["tipe"] == "PELAKU":
            kata = {k.lower() for k in re.findall(r"\w+", e["teks"])}
            if kata & (ISYARAT | {"yang"}):
                warn.append(f"V12: {tag} PELAKU memuat kata isyarat atau 'yang'")
        # V13
        if e["teks"].lower() in TERLALU_UMUM:
            warn.append(f"V13: {tag} rentang hanya kata ganti atau kata terlalu umum")
        sah.append(e)

    # V6, V7, V8 antarpasangan
    for i, x in enumerate(sah):
        for y in sah[i + 1:]:
            sx, sy = (x["mulai"], x["akhir"]), (y["mulai"], y["akhir"])
            tanda = "TUMPANG_LAIN" in (x["penanda"] or []) and "TUMPANG_LAIN" in (y["penanda"] or [])
            if sx == sy:
                ok = "SAMA_RENTANG" in (x["penanda"] or []) and "SAMA_RENTANG" in (y["penanda"] or [])
                msg = f"V6: {x['id']} dan {y['id']} rentang identik"
                if produksi or not ok:
                    gagal.append(msg + ("" if produksi else " tanpa penanda SAMA_RENTANG pada keduanya"))
                else:
                    warn.append(msg)
                continue
            dalam = None
            if sx[0] <= sy[0] and sy[1] <= sx[1]:
                dalam = (x, y)
            elif sy[0] <= sx[0] and sx[1] <= sy[1]:
                dalam = (y, x)
            if dalam:
                luar, inti = dalam
                if (luar["tipe"], inti["tipe"]) not in POLA_IZIN:
                    msg = f"V7: {inti['id']} ({inti['tipe']}) di dalam {luar['id']} ({luar['tipe']}) bukan pola yang diizinkan"
                    if produksi or not tanda:
                        gagal.append(msg + ("" if produksi else " dan tanpa TUMPANG_LAIN"))
                    else:
                        warn.append(msg)
            elif sx[0] < sy[1] and sy[0] < sx[1]:
                msg = f"V8: {x['id']} dan {y['id']} bersilang sebagian"
                if produksi or not tanda:
                    gagal.append(msg + ("" if produksi else " tanpa TUMPANG_LAIN"))
                else:
                    warn.append(msg)
    return gagal, warn


def _uji():
    ner = "Kemarin ada yang ngaku CS Shopee chat saya, kedok akun kena blokir, suruh transfer 500rb."
    contoh = {
        "doc_id": "CONTOH:0001", "versi_panduan": "v0.4", "tahap": "PILOT",
        "entitas": [
            {"id": "e1", "tipe": "PELAKU", "mulai": 23, "akhir": 32, "teks": "CS Shopee", "varian": None, "kanonik": None, "penanda": [], "alasan": None},
            {"id": "e2", "tipe": "PLATFORM", "mulai": 26, "akhir": 32, "teks": "Shopee", "varian": "BAKU", "kanonik": "Shopee", "penanda": [], "alasan": None},
            {"id": "e3", "tipe": "MODUS", "mulai": 50, "akhir": 66, "teks": "akun kena blokir", "varian": None, "kanonik": None, "penanda": [], "alasan": None},
            {"id": "e4", "tipe": "MODUS", "mulai": 68, "akhir": 88, "teks": "suruh transfer 500rb", "varian": None, "kanonik": None, "penanda": [], "alasan": None},
            {"id": "e5", "tipe": "NOMINAL", "mulai": 83, "akhir": 88, "teks": "500rb", "varian": None, "kanonik": None, "penanda": [], "alasan": None},
        ],
        "penanda_dokumen": [], "catatan": None,
    }
    g, w = validasi(contoh, ner, "CONTOH:0001", "PILOT", "v0.4")
    assert not g and not w, (g, w)
    # Kasus gagal yang harus tertangkap.
    salah = json.loads(json.dumps(contoh))
    salah["entitas"][0]["teks"] = "ngaku CS Shopee"; salah["entitas"][0]["mulai"] = 17
    g, _ = validasi(salah, ner, "CONTOH:0001", "PILOT", "v0.4")
    assert any(x.startswith("V12") for x in validasi(salah, ner, "CONTOH:0001", "PILOT", "v0.4")[1]), "V12 tidak tertangkap"
    salah = json.loads(json.dumps(contoh)); salah["entitas"][2]["mulai"] = 49
    g, _ = validasi(salah, ner, "CONTOH:0001", "PILOT", "v0.4")
    assert any(x.startswith("V2") for x in g), g
    salah = json.loads(json.dumps(contoh)); salah["entitas"][1]["tipe"] = "OBJEK"; salah["entitas"][1]["varian"] = None; salah["entitas"][1]["kanonik"] = None
    g, _ = validasi(salah, ner, "CONTOH:0001", "PILOT", "v0.4")
    assert any(x.startswith("V7") for x in g), g
    salah = json.loads(json.dumps(contoh)); salah["entitas"][1]["varian"] = None
    g, _ = validasi(salah, ner, "CONTOH:0001", "PILOT", "v0.4")
    assert any(x.startswith("V9") for x in g), g
    # Awalan di- pada PLATFORM sah (PANDUAN 2.4, contoh 16).
    ner2 = "Uang dishopeepay saya hilang"
    c2 = {"doc_id": "C2", "versi_panduan": "v0.4", "tahap": "PILOT", "entitas": [
        {"id": "e1", "tipe": "PLATFORM", "mulai": 7, "akhir": 16, "teks": "shopeepay", "varian": "BAKU", "kanonik": "ShopeePay", "penanda": [], "alasan": None}]}
    g, w = validasi(c2, ner2, "C2", "PILOT", "v0.4")
    assert not g, g
    print("Uji validator: semua lolos")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--uji", action="store_true")
    if ap.parse_args().uji:
        _uji()
    else:
        sys.exit("Pakai --uji, atau impor fungsi validasi() dari SIMPAN_ANOTASI.py")
