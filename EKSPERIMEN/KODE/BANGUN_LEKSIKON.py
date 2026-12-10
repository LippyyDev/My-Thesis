"""Membangun dan membekukan Leksikon Toleran (RENCANA Bagian 7; PROTOKOL 12.6).

Leksikon hanya berasal dari sumber eksternal yang dapat diaudit. Tidak ada nama yang
diambil dari teks korpus, dari atribut `kanonik`, atau dari contoh varian di panduan.

Sumber:
  S1  Direktori LPBBTI OJK per 31 Juli 2026, kolom nama sistem elektronik (94 entri).
      https://ojk.go.id/id/kanal/iknb/data-dan-statistik/direktori/fintech/Documents/
      Direktori%20Layanan%20Pendanaan%20Bersama%20Berbasis%20Teknologi%20Informasi%20Juli%202026.pdf
  S2  27 aplikasi Play Store yang ditetapkan untuk pengumpulan data (ID paket di
      DATA/PLAYSTORE/MENTAH/CHECKPOINT), dengan nama tampilan aplikasinya.
  S3  Kamus colloquial-indonesian-lexicon (Salsabila dkk., 2018), commit c710fa9f
      (12 April 2020). Dipakai dua cara: (a) sumber singkatan nama platform; hasilnya
      kosong, karena kamus tidak memuat singkatan nama platform; (b) penyaring: entri
      yang sama dengan kata baku umum di kolom `formal` dikeluarkan, karena akan
      menandai kata biasa sebagai nama.

Aturan:
  R1  Normalisasi pencocokan: huruf kecil, spasi dan tanda baca dibuang, huruf
      berulang diringkas (sama dengan langkah 1 Leksikon Toleran di RENCANA Bagian 7).
  R2  Entri dengan normalisasi kurang dari 3 huruf dikeluarkan (misalnya "X").
  R3  Entri yang normalisasinya sama dengan kata baku di kolom `formal` S3 dikeluarkan.
  R4  Nama aplikasi S2 juga dimasukkan dalam bentuk dasarnya, dengan membuang kata
      penjelas "Business", "Messenger", "Lite" dan isi tanda kurung dipecah.

Keluaran:
  KONFIGURASI/LEKSIKON/LEKSIKON_TOLERAN_V1.json   leksikon beku beserta metadata
  KONFIGURASI/LEKSIKON/LEKSIKON_TOLERAN_V1.sha256  sidik isi entri

Pemakaian (dari folder EKSPERIMEN):
  python KODE/BANGUN_LEKSIKON.py --kamus /path/colloquial-indonesian-lexicon.csv
"""

import argparse
import csv
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

VERSI = "V1"

S1_URL = ("https://ojk.go.id/id/kanal/iknb/data-dan-statistik/direktori/fintech/Documents/"
          "Direktori%20Layanan%20Pendanaan%20Bersama%20Berbasis%20Teknologi%20Informasi%20Juli%202026.pdf")
S1_OJK_LPBBTI = [
    "Danamas", "Amartha", "Dompet Kilat", "Boost", "Tokomodal", "Modalku", "KTA Kilat", "Kredit Pintar",
    "Finmas", "KlikA2C", "Akseleran", "Ammana", "PinjamanGo", "KoinP2P", "Pohondana", "Mekar", "AdaKami",
    "Esta Kapital", "KreditPro", "FINTAG", "RupiahCepat", "Crowdo", "Indodana", "JULO", "Pinjamin",
    "DanaKredi", "OVO Finansial", "PinjamModal", "Alami", "AwanTunai", "BantuFazz", "Singa", "Danamerdeka",
    "Easycash", "Pinjamyuk", "Finplus", "Uangme", "PinjamDuit", "DANA SYARIAH", "BATUMBU", "Cashcepat",
    "klikUMKM", "Pinjam Gampang", "cicil", "RpDana", "KrediOne", "Kredinesia", "Pintek", "ModalRakyat",
    "SOLUSIKU", "Cairin", "Danaku", "KLIK KAMI", "Duha SYARIAH", "Invoila", "Sanders One Stop Solution",
    "DanaBagus", "UKU", "KREDITO", "AdaPundi", "Lentera Dana Nusantara", "Modal Nasional", "Komunal",
    "Restock.ID", "Avantee", "Gradana", "Danacita", "Pijar", "Ivoji", "Indofund.id", "iGrow", "Danai.id",
    "DUMI", "LAHAN SIKAM", "qazwa.id", "KrediFazz", "KreditOK", "Aktivaku", "Danain", "Indosaku",
    "EDUFUND", "GandengTangan", "PAPITUPI SYARIAH", "BantuSaku", "danabijak", "AdaModal", "SamaKita",
    "KawanCicil", "KlikCair", "ETHIS", "SAMIR", "UATAS", "Asetku", "Findaya",
]
# ID paket (dari nama berkas CHECKPOINT) dan nama tampilan aplikasinya.
S2_PLAYSTORE = {
    "BLIBLI.MOBILE.COMMERCE": "Blibli",
    "COM.ADAKAMI.DANA.KREDIT.PINJAMAN": "AdaKami",
    "COM.BUKALAPAK.ANDROID": "Bukalapak",
    "COM.FACEBOOK.KATANA": "Facebook",
    "COM.FACEBOOK.LITE": "Facebook Lite",
    "COM.FINACCEL.ANDROID": "Kredivo",
    "COM.FINTOPIA.IDNEASYCASH.GOOGLE": "Easycash",
    "COM.GOJEK.GOPAY": "GoPay",
    "COM.INDODANA.APP": "Indodana",
    "COM.INSTAGRAM.ANDROID": "Instagram",
    "COM.LAZADA.ANDROID": "Lazada",
    "COM.MICHAT.MESSENGER": "MiChat",
    "COM.OLX.SOUTHASIA": "OLX",
    "COM.SHOPEE.ID": "Shopee",
    "COM.SHOPEEPAY.ID": "ShopeePay",
    "COM.TELKOM.MWALLET": "LinkAja",
    "COM.THECAROUSELL.CAROUSELL": "Carousell",
    "COM.TIKTOK.SELLER": "TikTok Shop",
    "COM.TOKOPEDIA.TKPD": "Tokopedia",
    "COM.TWITTER.ANDROID": "X (Twitter)",
    "COM.WHATSAPP": "WhatsApp Messenger",
    "COM.WHATSAPP.W4B": "WhatsApp Business",
    "COM.ZHILIAOAPP.MUSICALLY": "TikTok",
    "ID.DANA": "DANA",
    "IO.SILVRR.INSTALLMENT": "Akulaku",
    "ORG.TELEGRAM.MESSENGER": "Telegram",
    "OVO.ID": "OVO",
}
S3_KOMIT = "c710fa9f3f8d8727c24f3209f4f6a4b6ecaf6d8b"
PENJELAS = {"business", "messenger", "lite"}


def normal(s):
    s = re.sub(r"[^0-9a-z]", "", s.lower())
    return re.sub(r"(.)\1+", r"\1", s)


def bentuk_s2(label):
    """R4: pecah isi tanda kurung dan buang kata penjelas."""
    keluar = [label]
    m = re.match(r"^(.*?)\s*\((.*)\)\s*$", label)
    if m:
        keluar = [m.group(1), m.group(2)]
    hasil = []
    for x in keluar:
        hasil.append(x)
        kata = x.split()
        if len(kata) > 1 and kata[-1].lower() in PENJELAS:
            hasil.append(" ".join(kata[:-1]))
    return hasil


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kamus", required=True, help="Path colloquial-indonesian-lexicon.csv (S3)")
    arg = ap.parse_args()
    akar = Path(__file__).resolve().parents[1]

    kamus = list(csv.DictReader(open(arg.kamus, encoding="utf-8")))
    kata_baku = {normal(r["formal"]) for r in kamus if r["formal"].strip()}
    kanon_target = {normal(x) for x in S1_OJK_LPBBTI} | {normal(y) for v in S2_PLAYSTORE.values() for y in bentuk_s2(v)}
    singkatan = sorted({(r["slang"], r["formal"]) for r in kamus if normal(r["formal"]) in kanon_target})

    calon = [(x, x, "S1") for x in S1_OJK_LPBBTI]
    for label in S2_PLAYSTORE.values():
        for b in bentuk_s2(label):
            calon.append((b, b, "S2"))
    calon += [(s, f, "S3") for s, f in singkatan]

    entri, keluar, lihat = [], [], {}
    for teks, kanonik, sumber in calon:
        n = normal(teks)
        if len(n) < 3:
            keluar.append({"teks": teks, "sumber": sumber, "alasan": "R2: kurang dari 3 huruf"})
            continue
        if n in kata_baku:
            keluar.append({"teks": teks, "sumber": sumber, "alasan": "R3: sama dengan kata baku di kamus S3"})
            continue
        if n in lihat:
            lihat[n]["sumber"] = sorted(set(lihat[n]["sumber"]) | {sumber})
            continue
        e = {"entri": teks, "normal": n, "kanonik": kanonik, "sumber": [sumber]}
        lihat[n] = e
        entri.append(e)
    entri.sort(key=lambda e: e["normal"])

    isi = json.dumps([[e["entri"], e["normal"]] for e in entri], ensure_ascii=False, separators=(",", ":"))
    sidik = hashlib.sha256(isi.encode("utf-8")).hexdigest()
    hasil = {
        "versi": VERSI,
        "status": "BEKU",
        "tanggal_beku": datetime.date.today().isoformat(),
        "aturan": "Dibekukan sebelum pembagian data. Perubahan apa pun wajib versi baru, sebelum split.",
        "sumber": {
            "S1": {"nama": "Direktori LPBBTI OJK per 31 Juli 2026", "url": S1_URL, "jumlah": len(S1_OJK_LPBBTI)},
            "S2": {"nama": "27 aplikasi Play Store pengumpulan data", "jumlah": len(S2_PLAYSTORE), "id_paket": S2_PLAYSTORE},
            "S3": {"nama": "colloquial-indonesian-lexicon (Salsabila dkk., 2018)",
                   "url": "https://github.com/nasalsabila/kamus-alay", "komit": S3_KOMIT,
                   "pasangan_slang_cocok": len(singkatan),
                   "catatan": "Tidak ada singkatan nama platform (tokped, wa, ig, dsb.) di kamus ini; pasangan yang cocok hanya varian kata alami dan ikut dikeluarkan R3"},
        },
        "belum_tercakup": [
            "Bank umum: daftar resmi OJK Juni 2026 berformat xlsx belum terbaca; versi PDF yang terbaca adalah data lama (sekitar 2015) dan tidak dipakai",
            "Daftar PSE Kemkomdigi",
            "Singkatan nama platform: tidak ada sumber eksternal yang memuatnya",
            "Penyaring R3 hanya mengenal kata baku yang ada di kolom formal S3, sehingga nama yang juga kata umum (misalnya cicil, singa, mekar, pijar) tetap masuk; risikonya diukur lewat H4",
        ],
        "jumlah_entri": len(entri),
        "sha256_entri": sidik,
        "entri": entri,
        "dikeluarkan": keluar,
    }
    folder = akar / "KONFIGURASI" / "LEKSIKON"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"LEKSIKON_TOLERAN_{VERSI}.json").write_text(json.dumps(hasil, ensure_ascii=False, indent=1), encoding="utf-8")
    (folder / f"LEKSIKON_TOLERAN_{VERSI}.sha256").write_text(f"{sidik}  entri LEKSIKON_TOLERAN_{VERSI}\n", encoding="utf-8")
    print(f"{len(entri)} entri, {len(keluar)} dikeluarkan, singkatan dari kamus: {len(singkatan)}")
    for k in keluar:
        print("  keluar:", k["teks"], "|", k["alasan"])
    print("sha256:", sidik)


if __name__ == "__main__":
    sys.exit(main())
