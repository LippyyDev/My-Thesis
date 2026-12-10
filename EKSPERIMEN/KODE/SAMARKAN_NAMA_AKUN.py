"""Penyamaran tahap 2: nama orang, nama akun, surel, dan data pribadi lain.

Masukan : DATA/{SUMBER}/KANDIDAT_KORBAN/ULASAN_KORBAN_PENIPUAN_SAMAR.jsonl (hasil tahap 1)
Keluaran: DATA/{SUMBER}/KANDIDAT_KORBAN/ULASAN_KORBAN_PENIPUAN_SAMAR_FINAL.jsonl
          HASIL/SAMAR_LOG_TAHAP2.json (hanya hitungan, tanpa nilai asli)

Yang diganti:
1. Akun pseudonim seragam @userNNNNN (dan @/userNNNNN) menjadi nama akun rekaan yang
   beragam, supaya model tidak belajar jalan pintas "@user + 5 digit = akun".
2. Surel pseudonim penggunaNNNN@contoh.com menjadi surel rekaan yang beragam.
3. Nama orang, nama akun tanpa @, dan data lain (alamat, tanggal lahir) menurut daftar
   tinjauan manual PRIBADI_LOKAL/DAFTAR_SAMAR_TAHAP2.json. Daftar itu memuat data asli,
   sehingga tidak disimpan di repo. Entri tanpa doc_id berlaku untuk seluruh korpus
   (hanya untuk nama dua kata atau lebih); entri dengan doc_id berlaku untuk seluruh
   dokumen dalam kelompok duplikat (dup_group) dokumen itu.

Pengganti bersifat deterministik (HMAC-SHA256, kunci SAMAR_KUNCI yang sama dengan
tahap 1): nilai asli yang sama selalu mendapat pengganti yang sama. Pengganti nama
meniru gaya huruf aslinya (KAPITAL, kecil, Judul) dan jumlah katanya.

Catatan: berbeda dengan tahap 1, panjang teks dapat berubah. Tahap ini wajib selesai
sebelum anotasi, karena posisi karakter hanya berlaku pada teks akhir.

Pemakaian (dari folder EKSPERIMEN):
  export SAMAR_KUNCI='kunci-yang-sama-dengan-tahap-1'
  python KODE/SAMARKAN_NAMA_AKUN.py
"""

import datetime
import hashlib
import hmac
import json
import os
import re
import sys
from pathlib import Path

VERSI = "2.0"
SUMBER = ("PLAYSTORE", "X")

NAMA_DEPAN = [
    "Adit", "Agus", "Ahmad", "Aisyah", "Alya", "Anisa", "Arif", "Bagas", "Bayu", "Budi", "Cahya", "Citra",
    "Dani", "Dewi", "Dimas", "Dinda", "Eka", "Eko", "Fajar", "Farah", "Fitri", "Galih", "Gita", "Hana",
    "Hendra", "Ika", "Indah", "Intan", "Irfan", "Joko", "Kartika", "Kevin", "Laras", "Lestari", "Lia", "Maya",
    "Nadia", "Nanda", "Nia", "Novi", "Oki", "Putra", "Putri", "Raka", "Rani", "Ratna", "Reza", "Rina",
    "Rizal", "Sari", "Satria", "Sinta", "Tari", "Teguh", "Tika", "Tono", "Umi", "Vina", "Wahyu", "Wulan",
    "Yoga", "Yuli", "Zaki", "Zahra",
]
NAMA_BELAKANG = [
    "Pratama", "Saputra", "Wijaya", "Kurniawan", "Lestari", "Hidayat", "Rahmawati", "Setiawan", "Nugroho",
    "Santoso", "Permata", "Maharani", "Siregar", "Lubis", "Nasution", "Harahap", "Wibowo", "Susanti",
    "Purnama", "Ramadhan", "Anggraini", "Kusuma", "Fitriani", "Hakim", "Syahputra", "Utami", "Gunawan",
    "Halim", "Sihombing", "Pangestu", "Prasetyo", "Yuliani", "Firmansyah", "Rahayu", "Suryani", "Hasibuan",
]
KATA_AKUN = [
    "olshop", "store", "shop", "jastip", "official", "id", "murah", "trusted", "gallery", "collection",
    "real", "zone", "house", "corner", "daily", "project", "kpop", "tiket", "gadget", "beauty",
]
DOMAIN = ["gmail.com", "yahoo.com", "outlook.com", "ymail.com"]

POLA_AKUN_SERAGAM = re.compile(r"(?<![\w])(@/?)user(\d{5})(?!\d)")
POLA_SUREL_SERAGAM = re.compile(r"pengguna(\d+)@contoh\.com")


def kunci_rahasia():
    k = os.environ.get("SAMAR_KUNCI")
    if not k:
        sys.exit("SAMAR_KUNCI wajib diisi dengan kunci yang sama dengan tahap 1.")
    return k.encode("utf-8")


class Pengganti:
    def __init__(self, kunci):
        self.kunci = kunci
        self.peta = {}

    def _angka(self, jenis, nilai, i=0):
        h = hmac.new(self.kunci, f"{jenis}|{nilai}|{i}".encode("utf-8"), hashlib.sha256).digest()
        return int.from_bytes(h[:8], "big")

    def _pilih(self, daftar, jenis, nilai, i):
        return daftar[self._angka(jenis, nilai, i) % len(daftar)]

    @staticmethod
    def _gaya(asli, baru):
        huruf = [c for c in asli if c.isalpha()]
        if huruf and all(c.isupper() for c in huruf):
            return baru.upper()
        if huruf and all(c.islower() for c in huruf):
            return baru.lower()
        return baru

    def nama(self, asli):
        kunci = ("NAMA", re.sub(r"\s+", " ", asli.lower()))
        if kunci not in self.peta:
            n = len(asli.split())
            for coba in range(20):
                kata = [self._pilih(NAMA_DEPAN, "ND", kunci[1], coba)]
                for j in range(1, n):
                    kata.append(self._pilih(NAMA_BELAKANG, f"NB{j}", kunci[1], coba))
                baru = " ".join(kata)
                if baru.lower() != kunci[1]:
                    break
            self.peta[kunci] = baru
        return self._gaya(asli, self.peta[kunci])

    def akun(self, asli):
        kunci = ("AKUN", asli.lower())
        if kunci not in self.peta:
            a = self._pilih(NAMA_DEPAN, "AD", asli, 0).lower()
            b = self._pilih(KATA_AKUN, "AK", asli, 0)
            pola = self._angka("AP", asli) % 4
            angka = str(self._angka("AN", asli) % 100)
            self.peta[kunci] = [f"{a}{b}", f"{a}_{b}", f"{b}.{a}{angka}", f"{a}{angka}{b}"][pola]
        return self.peta[kunci]

    def surel(self, asli):
        kunci = ("SUREL", asli.lower())
        if kunci not in self.peta:
            a = self._pilih(NAMA_DEPAN, "SD", asli, 0).lower()
            b = self._pilih(NAMA_BELAKANG, "SB", asli, 0).lower()
            angka = str(self._angka("SN", asli) % 100)
            dom = self._pilih(DOMAIN, "SM", asli, 0)
            self.peta[kunci] = f"{a}.{b}{angka}@{dom}"
        return self.peta[kunci]


def pola_teks(teks):
    """Cocokkan utuh per kata, abaikan huruf besar, spasi di antara kata boleh beragam."""
    bagian = [re.escape(k) for k in teks.split()]
    return re.compile(r"(?<![\w])" + r"\s+".join(bagian) + r"(?![\w])", re.I)


def main():
    akar = Path(__file__).resolve().parents[1]
    kunci = kunci_rahasia()
    daftar_path = akar / "PRIBADI_LOKAL" / "DAFTAR_SAMAR_TAHAP2.json"
    if not daftar_path.exists():
        sys.exit(f"Daftar tinjauan tidak ditemukan: {daftar_path}")
    entri = json.loads(daftar_path.read_text(encoding="utf-8"))["entri"]
    for e in entri:
        if e["doc_id"] is None and len(e["teks"].split()) < 2:
            sys.exit(f"Entri global harus dua kata atau lebih: {e['teks']!r}")
    # Panjang dulu supaya nama lengkap diganti sebelum potongannya.
    entri.sort(key=lambda e: -len(e["teks"]))

    gen = Pengganti(kunci)
    dokumen = {}
    for src in SUMBER:
        p = akar / "DATA" / src / "KANDIDAT_KORBAN" / "ULASAN_KORBAN_PENIPUAN_SAMAR.jsonl"
        dokumen[src] = [json.loads(b) for b in open(p, encoding="utf-8")]
    grup_dok = {r["doc_id"]: r.get("dup_group") for rows in dokumen.values() for r in rows}

    def berlaku(e, r):
        if e["doc_id"] is None:
            return True
        if r["doc_id"] == e["doc_id"]:
            return True
        g = grup_dok.get(e["doc_id"])
        return g is not None and r.get("dup_group") == g

    log = {"versi_skrip": VERSI, "waktu": datetime.datetime.now().isoformat(timespec="seconds"),
           "sidik_kunci": hashlib.sha256(kunci).hexdigest()[:12], "jumlah_entri_daftar": len(entri), "sumber": {}}
    gagal = 0
    for src, rows in dokumen.items():
        st = {"dokumen": len(rows), "dokumen_berubah": 0, "akun_seragam": 0, "surel_seragam": 0,
              "NAMA": 0, "AKUN": 0, "LAIN": 0}
        for r in rows:
            asli = teks = r["nerText"]
            for e in entri:
                if not berlaku(e, r):
                    continue
                rx = pola_teks(e["teks"])
                if e["jenis"] == "NAMA":
                    teks, n = rx.subn(lambda m: gen.nama(m.group()), teks)
                elif e["jenis"] == "AKUN":
                    teks, n = rx.subn(lambda m: gen.akun(m.group()), teks)
                else:
                    teks, n = rx.subn(lambda m, e=e: e["pengganti"], teks)
                st[e["jenis"]] += n
            teks, n = POLA_AKUN_SERAGAM.subn(lambda m: m.group(1) + gen.akun("user" + m.group(2)), teks)
            st["akun_seragam"] += n
            teks, n = POLA_SUREL_SERAGAM.subn(lambda m: gen.surel(m.group()), teks)
            st["surel_seragam"] += n
            # Verifikasi per dokumen.
            for e in entri:
                if berlaku(e, r) and pola_teks(e["teks"]).search(teks) and pola_teks(e["teks"]).search(asli):
                    hasil = pola_teks(e["teks"]).search(teks).group()
                    # Pengganti boleh kebetulan memuat kata yang sama (mis. "Ahmad"); tandai bila persis sama.
                    if e["jenis"] != "NAMA" or hasil.lower() == e["teks"].lower():
                        gagal += 1
                        print(f"SISA: {r['doc_id']} {e['jenis']}", file=sys.stderr)
            if POLA_AKUN_SERAGAM.search(teks) or POLA_SUREL_SERAGAM.search(teks):
                gagal += 1
            if teks != asli:
                st["dokumen_berubah"] += 1
            r["nerText"] = teks
            r["samar_versi"] = VERSI
        out = akar / "DATA" / src / "KANDIDAT_KORBAN" / "ULASAN_KORBAN_PENIPUAN_SAMAR_FINAL.jsonl"
        with open(out, "w", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        log["sumber"][src] = st
        print(f"{src}: {st}")
    (akar / "HASIL" / "SAMAR_LOG_TAHAP2.json").write_text(json.dumps(log, ensure_ascii=False, indent=2), encoding="utf-8")
    if gagal:
        sys.exit(f"GAGAL: {gagal} nilai asli masih tersisa")
    print("Selesai tanpa sisa.")


if __name__ == "__main__":
    main()
