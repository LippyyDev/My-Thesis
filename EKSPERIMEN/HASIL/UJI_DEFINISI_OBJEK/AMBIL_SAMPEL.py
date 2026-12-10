import json,random,re,sys
put=int(sys.argv[1]); akar='../../'
KATA=re.compile(r"\b(beli|membeli|dibeli|pesan|memesan|dipesan|jual|menjual|dijual|jualan|tawar|menawarkan|ditawari)\b",re.I)
u=json.load(open(akar+'KONFIGURASI/SAMPEL/URUTAN_PILOT_V1.json'))['urutan']
sp=json.load(open(akar+'KONFIGURASI/SPLIT/SPLIT_V1.json'))['peta']
pakai=set(u[:1000])|{json.loads(l)['doc_id'] for l in open(akar+'KONFIGURASI/SAMPEL/SAMPEL_OBJEK_30.jsonl')}
import glob
for f in glob.glob('./PUTARAN_*_SAMPEL.jsonl'):
    pakai|={json.loads(l)['doc_id'] for l in open(f)}
dok={}
for s in ['PLAYSTORE','X']:
    for l in open(akar+f'DATA/{s}/KANDIDAT_KORBAN/ULASAN_KORBAN_PENIPUAN_SAMAR_FINAL.jsonl'):
        r=json.loads(l)
        if r['is_dup_rep'] and sp[r['doc_id']]=='LATIH' and r['doc_id'] not in pakai and KATA.search(r['nerText']):
            dok.setdefault(s,[]).append((r['doc_id'],r['nerText']))
rng=random.Random(20261211+put); out=[]
for s in ['PLAYSTORE','X']:
    out+=rng.sample(sorted(dok[s]),15)
with open(f'./PUTARAN_{put}_SAMPEL.jsonl','w') as f:
    for d,t in out: f.write(json.dumps({"doc_id":d,"nerText":t},ensure_ascii=False)+'\n')
print('putaran',put,'sampel',len(out),'calon tersisa',{k:len(v) for k,v in dok.items()})
