"""Penyamaran tahap 3: nama orang dan akun yang lolos tahap 2, dikerjakan SETELAH anotasi pilot.

Berbeda dengan tahap 2, pengganti selalu SAMA PANJANG dengan aslinya (per kata, dengan gaya huruf
dan tanda baca yang sama), sehingga posisi karakter pada label yang sudah ada tetap berlaku.

Masukan : PRIBADI_LOKAL/DAFTAR_SAMAR_TAHAP3.json (memuat nilai asli, JANGAN di-commit)
          Bentuk entri: {"jenis": "NAMA" | "AKUN", "teks": "...", "doc_id": "..." | null}
          doc_id null berlaku untuk seluruh korpus. Entri dengan doc_id berlaku untuk dokumen itu
          dan kelompok duplikatnya (dup_group).
Diubah  : semua salinan teks tersamarkan dan label (lihat BERKAS_TEKS, LABEL, PILOT_LABEL).
          Berkas sumber sebelum penyamaran (ULASAN_KORBAN_PENIPUAN.jsonl, _SAMAR.jsonl) tidak disentuh.
Keluaran: HASIL/SAMAR_LOG_TAHAP3.json (hitungan dan sidik berkas, tanpa nilai asli)

Kunci dibaca dari SAMAR_KUNCI. Bila kosong, dipakai kunci acak yang tidak disimpan, sehingga
pengganti tidak dapat dihitung ulang dari nama asli.

Pemakaian (dari folder EKSPERIMEN): python KODE/SAMARKAN_TAHAP3.py
Sesudahnya: python KODE/ANOTASI_BATCH.py gabung
"""

import datetime
import hashlib
import hmac
import json
import os
import re
import secrets
import sys
from pathlib import Path

VERSI = "3.0"
AKAR = Path(__file__).resolve().parents[1]
SUMBER = ("PLAYSTORE", "X")
PILOT = AKAR / "HASIL" / "ANOTASI" / "PILOT"

NAMA = """Ayu Ida Evi Eko Adi Ari Ika Ita Ria Tia Umi Uci
Adit Agus Alya Arif Budi Dani Dewi Dian Dina Dini Dodi Emma Fani Gita Hana Heri Iwan Joko Lina Lisa Mira Nina Rani Rina Rudi Tari Tika Tono Vina Yani Yoga Yuli Zaki
Adnan Bagas Cahya Citra Danar Deden Dimas Dinda Doni Edwin Fajar Farah Fitri Galih Hanif Hendy Intan Irfan Karin Kevin Laras Lukas Maya Nadia Nanda Novan Putra Putri Rafli Ratna Rizal Rizki Sinta Surya Teguh Wahyu Wulan Yanti Zahra
Aditya Ananda Andika Anggun Bahari Danang Fahmia Fauzan Febian Gilang Hakiki Hendra Ismail Jumadi Kirana Kusuma Lukman Marina Melati Mulyan Natali Nurani Permai Ramlan Ridwan Rosita Sandra Satria Selvia Septia Sugeng Suryan Tamara Utomo Vivian Wijaya Yulian Yunita Zulfan
Agustin Amalina Anggara Bastian Damayan Firdaus Fitriah Gunawan Handoko Haryadi Hidayah Hidayat Iskandar Kartika Lestari Mahendra Maulana Mulyana Nasution Nugraha Nurlela Oktavia Permana Permata Pertiwi Pramono Prasetya Pratama Purnama Rahayu Rahmadi Rosdian Saputra Safitri Santika Santoso Siregar Subagyo Sugianto Suhendi Sulaiman Suryadi Suryani Susanti Susanto Wahyuni Wardana Wibisono Yulianti
Anjarwati Aprilian Cahyadi Febriani Fitriani Handayani Hartanto Hasibuan Hermawan Indriani Julianto Kusnandar Maharani Marlinda Mulyadi Novianti Nurjanah Oktavian Prasetyo Purwanto Puspitas Rahmawan Ramadhan Ramdhani Rosalina Saraswati Sulistyo Suhartono Supriadi Suryanto Triyono Wulandari Yuliana Yulianto Kristian Wirawan Setiadi
Adriansyah Apriliani Dwiyanti Febrianto Firmansyah Hardianto Herlambang Hermansyah Kurniadi Kurniasih Kurniati Kusumawati Mardianto Nurhayati Oktaviani Pangestuti Rachmawati Rahmawati Septiani Setyawati Sulastri Supriyadi Suryaningsih Syahputra Triwahyuni Widyawati Wijayanto Wicaksono Pradipta Handayani Aprianto Irmawati Purnomosidi""".split()
KATA = """id shop toko mart sale beli kpop tiket acc moda idn olshop store jastip fashion gadget beauty corner gallery project rumah murah daily house pasar lapak""".split()
PERLEN = {}
for _n in dict.fromkeys(NAMA):
    PERLEN.setdefault(len(_n), []).append(_n)
KATALEN = {}
for _k in KATA:
    KATALEN.setdefault(len(_k), []).append(_k)


class Pengganti:
    def __init__(self, kunci, larangan):
        self.kunci, self.larangan, self.peta = kunci, larangan, {}

    def _acak(self, *bagian):
        h = hmac.new(self.kunci, "|".join(map(str, bagian)).encode("utf-8"), hashlib.sha256).digest()
        return int.from_bytes(h[:8], "big")

    def _huruf(self, w, jenis, coba):
        """Kata pengganti sepanjang len(w): satu nama, atau untuk akun gabungan nama dan kata usaha."""
        n, pilihan = len(w), []
        if n in PERLEN:
            pilihan += PERLEN[n]
        if jenis == "AKUN" or not pilihan:
            pilihan += [a + b for i in range(3, n - 1) for a in PERLEN.get(i, []) for b in KATALEN.get(n - i, [])]
        if not pilihan:
            pilihan = ["".join("aiueo"[self._acak(w, i, coba) % 5] if i % 2 else "bdkmnrst"[self._acak(w, i, coba) % 8]
                               for i in range(n))]
        return pilihan[self._acak("H", w, coba) % len(pilihan)].lower()

    @staticmethod
    def _gaya(asli, baru):
        if asli.isupper():
            return baru.upper()
        if asli.islower():
            return baru
        if asli[0].isupper() and asli[1:].islower():
            return baru.capitalize()
        return "".join(b.upper() if a.isupper() else b for a, b in zip(asli, baru))

    def ganti(self, teks, jenis):
        keluar = []
        for m in re.finditer(r"[A-Za-z]+|\d+|[^A-Za-z\d]+", teks):
            w = m.group()
            if w.isdigit():
                k = ("ANGKA", w)
                if k not in self.peta:
                    for coba in range(50):
                        a = self._acak("A", w, coba)
                        b = str(a % 9 + 1) + "".join(str(self._acak("A", w, coba, i) % 10) for i in range(1, len(w)))
                        if b != w:
                            break
                    self.peta[k] = b
                keluar.append(self.peta[k])
            elif w.isascii() and w.isalpha():
                k = (jenis, w.lower())
                if k not in self.peta:
                    for coba in range(200):
                        b = self._huruf(w.lower(), jenis, coba)
                        if b not in self.larangan and b not in self.peta.values():
                            break
                    self.peta[k] = b
                keluar.append(self._gaya(w, self.peta[k]))
            else:
                keluar.append(w)
        baru = "".join(keluar)
        assert len(baru) == len(teks) and baru.lower() != teks.lower()
        return baru


def pola(teks):
    return re.compile(r"(?<!\w)" + r"\s+".join(map(re.escape, teks.split())) + r"(?!\w)", re.I)


def sha(p):
    return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def main():
    daftar = AKAR / "PRIBADI_LOKAL" / "DAFTAR_SAMAR_TAHAP3.json"
    entri = json.loads(daftar.read_text(encoding="utf-8"))["entri"]
    for e in entri:
        e["rx"] = pola(e["teks"])
    entri.sort(key=lambda e: -len(e["teks"]))
    kunci = os.environ.get("SAMAR_KUNCI", "").encode("utf-8") or secrets.token_bytes(32)
    gen = Pengganti(kunci, {w.lower() for e in entri for w in re.findall(r"[A-Za-z]+", e["teks"])})

    sumber = {s: AKAR / "DATA" / s / "KANDIDAT_KORBAN" / "ULASAN_KORBAN_PENIPUAN_SAMAR_FINAL.jsonl" for s in SUMBER}
    baris = {s: [json.loads(b) for b in p.read_text(encoding="utf-8").split("\n") if b] for s, p in sumber.items()}
    # Nomor dup_group hanya unik di dalam satu sumber, jadi kelompok = (sumber, dup_group).
    grup = {r["doc_id"]: (s, r["dup_group"]) for s, rows in baris.items() for r in rows}
    tak_ada = [e["doc_id"] for e in entri if e["doc_id"] and e["doc_id"] not in grup]
    if tak_ada:
        sys.exit(f"doc_id tidak dikenal: {tak_ada}")

    def samarkan(teks, did):
        n = 0
        for e in entri:
            if e["doc_id"] and grup[did] != grup[e["doc_id"]]:
                continue
            teks, k = e["rx"].subn(lambda m, j=e["jenis"]: gen.ganti(m.group(), j), teks)
            n += k
            e["n"] = e.get("n", 0) + k
        return teks, n

    log = {"versi_skrip": VERSI, "waktu": datetime.datetime.now().isoformat(timespec="seconds"),
           "jumlah_entri_daftar": len(entri), "sha256_sebelum": {}, "sha256_sesudah": {}, "sumber": {}}
    baru = {}
    for s, rows in baris.items():
        log["sha256_sebelum"][s] = sha(sumber[s])
        st = {"dokumen_berubah": 0, "penggantian": 0}
        for r in rows:
            t, n = samarkan(r["nerText"], r["doc_id"])
            assert len(t) == len(r["nerText"])
            st["dokumen_berubah"] += bool(n)
            st["penggantian"] += n
            baru[r["doc_id"]] = t
            if n:
                r["nerText"], r["samar_versi"] = t, VERSI
        sumber[s].write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8", newline="\n")
        log["sha256_sesudah"][s] = sha(sumber[s])
        log["sumber"][s] = st
    kosong = [i for i, e in enumerate(entri) if not e.get("n")]
    if kosong:
        print(f"PERINGATAN: {len(kosong)} entri tidak ditemukan di teks (nomor urut {kosong})", file=sys.stderr)

    # Salinan teks: batch pilot, sampel OBJEK, dan sampel uji definisi.
    salinan = sorted((AKAR / "KONFIGURASI" / "SAMPEL").rglob("*.jsonl")) + \
        sorted((AKAR / "HASIL" / "UJI_DEFINISI_OBJEK").glob("*.jsonl"))
    label = sorted((PILOT / "LABEL").glob("*.json"))
    ubah_salinan = ubah_label = ubah_entitas = 0

    def betulkan(r):
        """Isi `teks` entitas diambil ulang dari posisi; keterangan bebas ikut disamarkan."""
        nonlocal ubah_entitas
        for e in r["entitas"]:
            t = baru[r["doc_id"]][e["mulai"]:e["akhir"]]
            ubah_entitas += t != e["teks"]
            e["teks"] = t
            if e.get("alasan"):
                e["alasan"] = samarkan(e["alasan"], r["doc_id"])[0]
        if r.get("catatan"):
            r["catatan"] = samarkan(r["catatan"], r["doc_id"])[0]

    for p in salinan:
        isi = p.read_text(encoding="utf-8")
        rows = [json.loads(b) for b in isi.split("\n") if b]
        for r in rows:
            if "nerText" in r:
                r["nerText"] = baru[r["doc_id"]]
            if "entitas" in r:
                betulkan(r)
        keluar = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
        if keluar != isi:
            p.write_text(keluar, encoding="utf-8", newline="\n")
            ubah_salinan += 1
    ubah_entitas = 0
    for p in label:
        isi = p.read_text(encoding="utf-8")
        r = json.loads(isi)
        betulkan(r)
        keluar = json.dumps(r, ensure_ascii=False, indent=1)
        if keluar != isi:
            p.write_text(keluar, encoding="utf-8", newline="\n")
            ubah_label += 1
    log["salinan_teks_berubah"], log["berkas_label_berubah"], log["entitas_teks_berubah"] = ubah_salinan, ubah_label, ubah_entitas
    (AKAR / "HASIL" / "SAMAR_LOG_TAHAP3.json").write_text(json.dumps(log, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
    print(json.dumps(log, ensure_ascii=False, indent=1))
    sisa = sum(bool(e["rx"].search(t)) for d, t in baru.items() for e in entri if e["doc_id"] in (None, d))
    if sisa:
        sys.exit(f"GAGAL: {sisa} nilai asli masih tersisa")
    print("Selesai tanpa sisa untuk entri di daftar. Jalankan: python KODE/ANOTASI_BATCH.py gabung")


if __name__ == "__main__":
    main()
