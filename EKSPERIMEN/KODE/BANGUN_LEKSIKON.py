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
  S4  Daftar kata KBBI edisi 3 (2001), berkas 01-kbbi3-2001-sort-alpha.lst dari
      https://github.com/geovedi/indonesian-wordlist commit 77f0b96f (domain publik).
      Dipakai hanya untuk aturan R5.
  S5  Daftar Peserta BI-FAST, Bank Indonesia, per 24 September 2026 (127 baris), nama
      badan hukum bank. https://www.bi.go.id/id/fungsi-utama/sistem-pembayaran/ritel/
      infrastruktur/Documents/List-Peserta-BI-FAST.pdf
  S6  Dokumentasi Xendit "Indonesia Banks Coverage": kode channel bank dan singkatan
      di dalam tanda kurung pada kolom nama (diakses 10 Desember 2026).
      https://docs.xendit.co/multicurrency-crossborder-payouts/corridors
  S7  Aplikator transportasi daring yang disebut dalam evaluasi Kemenhub atas aturan
      tarif ojol (Kontan, 2026): GoTo, Grab, Maxim, inDrive; ditambah nama layanan
      Gojek (Katadata, 25 Juni 2026).

Aturan:
  R1  Normalisasi pencocokan: huruf kecil, spasi dan tanda baca dibuang, huruf
      berulang diringkas (sama dengan langkah 1 Leksikon Toleran di RENCANA Bagian 7).
  R2  Entri dengan normalisasi kurang dari 3 huruf dikeluarkan (misalnya "X").
  R3  Entri yang normalisasinya sama dengan kata baku di kolom `formal` S3 dikeluarkan.
  R5  Setiap entri diberi label risiko menurut batas kata yang tertulis pada nama
      resminya (spasi dan huruf kapital tengah, misalnya Ada|Kami): KATA_UMUM bila
      satu bagian dan bagian itu kata KBBI (S4), boleh dengan akhiran -ku/-mu/-in/-nya;
      FRASA_UMUM bila dua bagian atau lebih dan semuanya kata KBBI; selain itu
      NAMA_KHAS. Label ini tidak membuang entri. Ia menjadi fitur yang memberi tahu
      model bahwa kecocokan entri itu berisiko salah (RENCANA Bagian 7).
  R6  S5: hanya baris yang memuat BANK atau BPD, kecuali BANK INDONESIA (bank sentral).
      Token badan hukum dibuang (PT, Tbk, PERSERO, KC, N.A, LTD, AG) beserta penanda
      UUS; varian UUS dan induknya menjadi satu entri lewat normalisasi.
  R7  S6: kode channel tanpa awalan ID_ dan akhiran _UUS/_SYR, garis bawah menjadi spasi.
      Kode yang hanya berupa nama wilayah atau negara dibuang (daftar WILAYAH di bawah),
      karena nama wilayah saja (misalnya "Bali", "Papua") bukan nama bank; bentuk
      lengkapnya tetap masuk lewat S5 (misalnya "BPD Bali"). Singkatan dalam tanda
      kurung juga dimasukkan, kecuali yang berupa nama wilayah (DIY).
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

VERSI = "V3"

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
S5_URL = ("https://www.bi.go.id/id/fungsi-utama/sistem-pembayaran/ritel/infrastruktur/"
          "Documents/List-Peserta-BI-FAST.pdf")
S5_BIFAST = [
    "PT. BPD BALI", "PT BANK RAYA INDONESIA, TBK", "PT ALLO BANK INDONESIA, TBK", "PT BANK ANZ INDONESIA",
    "PT AIRPAY INTERNATIONAL", "PT. BANK PANIN DUBAI SYARIAH", "BANK ARTHA GRAHA INTERNASIONAL",
    "PT. BANK QNB INDONESIA TBK", "PT BANK BUMI ARTA", "PT. BANK PERMATA,TBK", "PT. BANK UOB INDONESIA",
    "PT. BANK DIGITAL BCA", "PT BANK KB INDONESIA, TBK", "PT. BANK CAPITAL INDONESIA TBK",
    "PT. BANK DANAMON INDONESIA Tbk.", "PT. BANK DKI", "PT. BANK INDEX SELINDO", "PT. BANK OF CHINA (HONG KONG)",
    "PT Bank of India Indonesia Tbk", "PT. BANK MANDIRI (PERSERO) TBK", "PT. BANK MULTIARTA SENTOSA TBK",
    "PT. BANK CIMB NIAGA TBK", "PT. BANK NEGARA INDONESIA", "PT BANK BNP PARIBAS INDONESIA",
    "BANK OF AMERICA, N.A", "MUFG Bank, LTD.", "PT. BANK RESONA PERDANIA", "PT. BANK RAKYAT INDONESIA",
    "PT. BANK WOORI SAUDARA INDONESIA", "PT. BANK SYARIAH INDONESIA", "PT. BPD SUMSEL BABEL",
    "PT. BANK BCA SYARIAH", "PT. BANK TABUNGAN NEGARA", "PT. BANK MNC INTERNASIONAL TBK",
    "PT KROM BANK INDONESIA, TBK", "PT. BANK MEGA SYARIAH", "PT. BANK CENTRAL ASIA Tbk.",
    "KC JPMORGAN CHASE BANK, N.A", "PT BANK JTRUST INDONESIA, TBK", "CITIBANK, NA", "PT. BANK CTBC INDONESIA",
    "PT. ESPAY DEBIT INDONESIA KOE", "PT. BANK DBS INDONESIA", "DEUTSCHE BANK AG", "PT SUPER BANK INDONESIA",
    "PT. BANK GANESHA TBK", "PT BANK HIBANK INDONESIA", "PT. BANK KEB HANA INDONESIA", "PT. BANK HSBC INDONESIA",
    "PT. BANK INA PERDANA TBK.", "PT. BANK MAYBANK INDONESIA TBK", "PT. BANK IBK INDONESIA, TBK",
    "PT. BANK ICBC INDONESIA", "BANK INDONESIA", "PT BANK JAGO, TBK", "PT. BANK SAQU INDONESIA", "PT. KSEI",
    "PT OKE INDONESIA TBK", "PT BANK AMAR INDONESIA", "PT. BANK MASPION INDONESIA, TBK",
    "PT. BANK MAYAPADA INTL TBK", "PT. BANK CHINA CONSTRUCTION, TBK", "PT. BANK MESTIKA DHARMA, TBK",
    "PT BANK SHINHAN INDONESIA", "PT. BANK MEGA Tbk.", "PT. BANK MIZUHO INDONESIA", "PT. BANK MUAMALAT Tbk.",
    "PT BANK NANO SYARIAH", "PT. BANK ALADIN SYARIAH TBK", "PT. BANK OCBC NISP, Tbk.", "PT BANK NATIONALNOBU TBK.",
    "PT. BPD BANTEN, TBK", "PT. BPD BENGKULU", "PT. BPD PAPUA", "PT. BPD JABAR & BANTEN, TBK", "PT. BPD JAWA TENGAH",
    "PT. BPD JAMBI", "PT BPD JAWA TIMUR TBK", "PT. BPD KALIMANTAN BARAT", "PT. BPD KALIMANTAN TENGAH",
    "PT. BPD KALIMANTAN SELATAN", "PT. BPD KALTIM DAN KALTARA", "PT BPD LAMPUNG", "PT. BPD MALUKU DAN MALUKU UTARA",
    "PT. BANK NTB SYARIAH", "PT. BPD NTT", "PT. BPD RIAU KEPRI SYARIAH", "PT. BANK NAGARI", "PT. BPD SUMATERA UTARA",
    "PT BPD SULAWESI TENGAH", "PT. BPD SULAWESI TENGGARA", "PT. BANK SULSELBAR", "PT. BPD SULUT GORONTALO",
    "PT. BANK BPD DIY", "PT. PAN INDONESIA BANK TBK.", "PT. BANK BTPN SYARIAH TBK", "PT. BANK SAHABAT SAMPOERNA",
    "PT BANK SBI INDONESIA", "PT. BANK SINARMAS", "STANDARD CHARTERED BANK", "PT BANK KB BUKOPIN SYARIAH",
    "PT. BANK MANDIRI TASPEN", "PT. BANK SEABANK INDONESIA", "PT. BANK SMBC INDONESIA TBK", "PT BANK SYARIAH NASIONAL",
    "PT. BANK ACEH SYARIAH", "PT. BANK JAGO TBK UUS", "PT. BANK PERMATA,TBK UUS", "PT. BANK DANAMON INDONESIA UUS",
    "PT. BANK MAYBANK INDONESIA - UUS", "PT. BANK DKI UUS", "PT. BANK JABAR BANTEN SYARIAH", "PT. BPD JAWA TENGAH UUS",
    "PT. BPD JAMBI UUS", "PT. BPD JAWA TIMUR UUS", "PT. BPD KALIMANTAN BARAT UUS", "PT. BPD KALIMANTAN SELATAN UUS",
    "PT. BPD KALTIM DAN KALTARA UUS", "PT. BANK CIMB NIAGA TBK - UUS", "PT. BANK OCBC NISP UUS", "PT. BANK NAGARI - UUS",
    "PT. BPD SUMSEL BABEL - UUS", "PT.BPD SUMATERA UTARA UUS", "PT. BANK SULSELBAR UUS", "PT BPD DIY - UUS",
    "PT. BANK VICTORIA INTERNATIONAL", "PT. BANK NEO COMMERCE",
]
S6_URL = "https://docs.xendit.co/multicurrency-crossborder-payouts/corridors"
S6_KODE = (
    "ID_BCA ID_MANDIRI ID_CIMB ID_DANAMON ID_PERMATA ID_PANIN ID_SINARMAS ID_AGRONIAGA ID_ANZ ID_ARTHA "
    "ID_BISNIS_INTERNASIONAL ID_BJB ID_BJB_SYR ID_BNP_PARIBAS ID_BUKOPIN ID_BUMI_ARTA ID_CAPITAL ID_BCA_SYR "
    "ID_BCA_DIGITAL ID_CHINATRUST ID_CIMB_UUS ID_COMMONWEALTH ID_DANAMON_UUS ID_DBS ID_AMAR ID_DKI ID_DKI_UUS "
    "ID_FAMA ID_GANESHA ID_HANA ID_ICBC ID_INA_PERDANA ID_INDEX_SELINDO ID_JASA_JAKARTA ID_MASPION ID_MAYAPADA "
    "ID_MAYBANK_SYR ID_MAYORA ID_MEGA ID_MESTIKA_DHARMA ID_MIZUHO ID_MNC_INTERNASIONAL ID_MUAMALAT "
    "ID_MULTI_ARTA_SENTOSA ID_NATIONALNOBU ID_OCBC ID_OCBC_UUS ID_BAML ID_BOC ID_INDIA ID_TOKYO ID_PANIN_SYR "
    "ID_PERMATA_UUS ID_RABOBANK ID_RESONA ID_SAHABAT_SAMPOERNA ID_SBI_INDONESIA ID_BUKOPIN_SYR ID_MEGA_SYR "
    "ID_BTN ID_BTN_UUS ID_TABUNGAN_PENSIUNAN_NASIONAL ID_UOB ID_VICTORIA_INTERNASIONAL ID_VICTORIA_SYR ID_WOORI "
    "ID_ACEH ID_ACEH_UUS ID_BALI ID_BENGKULU ID_DAERAH_ISTIMEWA ID_DAERAH_ISTIMEWA_UUS ID_JAMBI ID_JAMBI_UUS "
    "ID_JAWA_TENGAH ID_JAWA_TENGAH_UUS ID_JAWA_TIMUR ID_JAWA_TIMUR_UUS ID_KALIMANTAN_BARAT "
    "ID_KALIMANTAN_BARAT_UUS ID_KALIMANTAN_SELATAN ID_KALIMANTAN_SELATAN_UUS ID_KALIMANTAN_TENGAH "
    "ID_KALIMANTAN_TIMUR ID_KALIMANTAN_TIMUR_UUS ID_LAMPUNG ID_MALUKU ID_NUSA_TENGGARA_BARAT "
    "ID_NUSA_TENGGARA_TIMUR ID_PAPUA ID_RIAU_DAN_KEPRI ID_SULAWESI ID_SULAWESI_TENGGARA ID_SULSELBAR "
    "ID_SULSELBAR_UUS ID_SULUT ID_SUMATERA_BARAT ID_SUMATERA_BARAT_UUS ID_SUMSEL_DAN_BABEL "
    "ID_SUMSEL_DAN_BABEL_UUS ID_SUMUT ID_SUMUT_UUS ID_CITIBANK ID_DEUTSCHE ID_HSBC ID_JPMORGAN ID_PRIMA_MASTER "
    "ID_STANDARD_CHARTERED ID_BRI ID_BNI ID_MAYBANK ID_SHINHAN ID_MANDIRI_TASPEN ID_QNB_INDONESIA ID_BANTEN "
    "ID_JTRUST ID_BTPN_SYARIAH ID_CCB ID_SINARMAS_UUS ID_AMAR ID_OKE ID_BSI ID_ALADIN ID_ALLO ID_BNC ID_IBK "
    "ID_JAGO ID_SEABANK"
).split()
S6_KURUNG = ["BCA", "BluBCA", "BTN", "DIY", "BRI", "BNI", "BSI"]
WILAYAH = {
    "ACEH", "BALI", "BENGKULU", "DAERAH ISTIMEWA", "JAMBI", "JAWA TENGAH", "JAWA TIMUR", "KALIMANTAN BARAT",
    "KALIMANTAN SELATAN", "KALIMANTAN TENGAH", "KALIMANTAN TIMUR", "LAMPUNG", "MALUKU", "NUSA TENGGARA BARAT",
    "NUSA TENGGARA TIMUR", "PAPUA", "RIAU DAN KEPRI", "SULAWESI", "SULAWESI TENGGARA", "SULSELBAR", "SULUT",
    "SUMATERA BARAT", "SUMSEL DAN BABEL", "SUMUT", "BANTEN", "DKI", "INDIA", "TOKYO", "DIY",
}
S7_TRANSPORTASI = ["GoTo", "Gojek", "Grab", "Maxim", "inDrive"]
TOKEN_HUKUM = re.compile(r"\b(PT\.?|TBK\.?|Tbk\.?|\(PERSERO\)|KC|N\.A|NA|LTD\.?|AG|UUS)(?=\W|$)", re.I)


def bersih_s5(nama):
    """R6: buang token badan hukum dan penanda UUS."""
    n = re.sub(r"\(PERSERO\)", " ", nama, flags=re.I)
    n = TOKEN_HUKUM.sub(" ", n)
    n = re.sub(r"[,\-]", " ", n)
    n = re.sub(r"^\s*\.", " ", n)
    return re.sub(r"\s+", " ", n).strip(" .")


S3_KOMIT = "c710fa9f3f8d8727c24f3209f4f6a4b6ecaf6d8b"
PENJELAS = {"business", "messenger", "lite"}


def normal(s):
    s = re.sub(r"[^0-9a-z]", "", s.lower())
    return re.sub(r"(.)\1+", r"\1", s)


AKHIRAN = ("ku", "mu", "in", "nya")


def bagian_resmi(teks):
    """Pecah nama pada batas kata yang tertulis: spasi, titik, dan huruf kapital tengah."""
    teks = re.sub(r"\.(id|co)$", "", teks, flags=re.I)
    keluar = []
    for w in re.split(r"[\s._-]+", teks):
        if not w:
            continue
        keluar += [w] if w.isupper() else re.findall(r"[A-Z]?[a-z]+|[A-Z]+(?![a-z])|\d+", w)
    return [x.lower() for x in keluar if x]


def label_risiko(teks, kbbi):
    def umum(x):
        if x in kbbi:
            return True
        return any(x.endswith(a) and len(x) - len(a) >= 3 and x[:-len(a)] in kbbi for a in AKHIRAN)
    b = bagian_resmi(teks)
    if len(b) == 1 and umum(b[0]):
        return "KATA_UMUM"
    if len(b) >= 2 and all(umum(x) for x in b):
        return "FRASA_UMUM"
    return "NAMA_KHAS"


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
    ap.add_argument("--kbbi", required=True, help="Path 01-kbbi3-2001-sort-alpha.lst (S4)")
    arg = ap.parse_args()
    akar = Path(__file__).resolve().parents[1]

    kamus = list(csv.DictReader(open(arg.kamus, encoding="utf-8")))
    kata_baku = {normal(r["formal"]) for r in kamus if r["formal"].strip()}
    kbbi = {b.strip().lower() for b in open(arg.kbbi, encoding="utf-8", errors="ignore")
            if re.fullmatch(r"[a-z]{2,}", b.strip().lower())}
    kanon_target = {normal(x) for x in S1_OJK_LPBBTI} | {normal(y) for v in S2_PLAYSTORE.values() for y in bentuk_s2(v)}
    singkatan = sorted({(r["slang"], r["formal"]) for r in kamus if normal(r["formal"]) in kanon_target})

    calon = [(x, x, "S1") for x in S1_OJK_LPBBTI]
    for label in S2_PLAYSTORE.values():
        for b in bentuk_s2(label):
            calon.append((b, b, "S2"))
    calon += [(s, f, "S3") for s, f in singkatan]
    for nama in S5_BIFAST:
        atas = nama.upper()
        if ("BANK" in atas or "BPD" in atas) and atas.strip() != "BANK INDONESIA":
            b = bersih_s5(nama)
            calon.append((b, b, "S5"))
    for kode in S6_KODE:
        k = re.sub(r"_(UUS|SYR)$", "", kode[3:]).replace("_", " ")
        if k not in WILAYAH:
            calon.append((k, k, "S6"))
    calon += [(k, k, "S6") for k in S6_KURUNG if k.upper() not in WILAYAH]
    calon += [(t, t, "S7") for t in S7_TRANSPORTASI]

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
        e = {"entri": teks, "normal": n, "kanonik": kanonik, "sumber": [sumber], "risiko": label_risiko(teks, kbbi)}
        lihat[n] = e
        entri.append(e)
    entri.sort(key=lambda e: e["normal"])

    isi = json.dumps([[e["entri"], e["normal"], e["risiko"]] for e in entri], ensure_ascii=False, separators=(",", ":"))
    sidik = hashlib.sha256(isi.encode("utf-8")).hexdigest()
    hasil = {
        "versi": VERSI,
        "status": "BEKU",
        "tanggal_beku": datetime.date.today().isoformat(),
        "aturan": "Dibekukan sebelum pembagian data. Perubahan apa pun wajib versi baru, sebelum split.",
        "sumber": {
            "S1": {"nama": "Direktori LPBBTI OJK per 31 Juli 2026", "url": S1_URL, "jumlah": len(S1_OJK_LPBBTI)},
            "S2": {"nama": "27 aplikasi Play Store pengumpulan data", "jumlah": len(S2_PLAYSTORE), "id_paket": S2_PLAYSTORE},
            "S5": {"nama": "Daftar Peserta BI-FAST, Bank Indonesia, per 24 September 2026", "url": S5_URL, "jumlah_baris": len(S5_BIFAST)},
            "S6": {"nama": "Xendit, Indonesia Banks Coverage (kode channel dan singkatan)", "url": S6_URL,
                   "diakses": "2026-12-10", "jumlah_kode": len(S6_KODE)},
            "S7": {"nama": "Aplikator transportasi daring dalam evaluasi Kemenhub (Kontan, 2026) dan Gojek (Katadata, 25 Juni 2026)",
                   "url": ["https://industri.kontan.co.id/news/aturan-tarif-ojol-928-mulai-berlaku-pemerintah-klaim-berjalan-baik",
                           "https://katadata.co.id/digital/startup/6a3ce121f15e2/gojek-dan-grab-terapkan-komisi-8-maxim-tunggu-perpres-terbit"]},
            "S3": {"nama": "colloquial-indonesian-lexicon (Salsabila dkk., 2018)",
                   "url": "https://github.com/nasalsabila/kamus-alay", "komit": S3_KOMIT,
                   "pasangan_slang_cocok": len(singkatan),
                   "catatan": "Tidak ada singkatan nama platform (tokped, wa, ig, dsb.) di kamus ini; pasangan yang cocok hanya varian kata alami dan ikut dikeluarkan R3"},
        },
        "S4": {"nama": "Daftar kata KBBI edisi 3 (2001)", "url": "https://github.com/geovedi/indonesian-wordlist",
               "komit": "77f0b96fe5b4897a45b9e080a8b4b8582af7ba47", "berkas": "01-kbbi3-2001-sort-alpha.lst"},
        "risiko": {k: sum(1 for e in entri if e["risiko"] == k) for k in ("NAMA_KHAS", "KATA_UMUM", "FRASA_UMUM")},
        "belum_tercakup": [
            "Game dan layanan lain yang menerima pembayaran: tidak ditemukan daftar resmi; memilih judul populer secara bebas akan subjektif",
            "Bank Perekonomian Rakyat (BPR): tidak termasuk peserta BI-FAST",
            "Daftar PSE Kemkomdigi",
            "Singkatan nama platform: tidak ada sumber eksternal yang memuatnya",
            "Penyaring R3 hanya mengenal kata baku yang ada di kolom formal S3, sehingga nama yang juga kata umum (misalnya cicil, singa, mekar, pijar) tetap masuk; risikonya diukur lewat H4",
        ],
        "jumlah_entri": len(entri),
        "sha256_entri": sidik,
        "entri": entri,
        "dikeluarkan": keluar,
    }
    hasil["sumber"]["S4"] = hasil.pop("S4")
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
