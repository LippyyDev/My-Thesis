import json,sys,collections
put=sys.argv[1]; D='./'
src={json.loads(l)['doc_id']:json.loads(l)['nerText'] for l in open(f'{D}PUTARAN_{put}_SAMPEL.jsonl')}
def load(f): return {json.loads(l)['doc_id']:json.loads(l)['objek'] for l in open(f)}
A,B=load(f'{D}PUTARAN_{put}_A.jsonl'),load(f'{D}PUTARAN_{put}_B.jsonl')
assert set(A)==set(src)==set(B),'dokumen tidak lengkap'
salah=[(n,d,e['teks']) for n,X in (('A',A),('B',B)) for d,es in X.items() for e in es if src[d][e['mulai']:e['akhir']]!=e['teks']]
sA={(d,e['mulai'],e['akhir']) for d,es in A.items() for e in es}; sB={(d,e['mulai'],e['akhir']) for d,es in B.items() for e in es}
tp=len(sA&sB); f1=2*tp/(len(sA)+len(sB)) if sA or sB else 1.0
print(f"PUTARAN {put}: A={len(sA)} B={len(sB)} sama={tp} F1 strict={f1:.3f} | posisi salah={len(salah)} {salah[:3]}")
print('dokumen sepakat penuh',sum(1 for d in src if {(e['mulai'],e['akhir']) for e in A[d]}=={(e['mulai'],e['akhir']) for e in B[d]}),'/',len(src))
for d in src:
    a={(e['mulai'],e['akhir']):e for e in A[d]}; b={(e['mulai'],e['akhir']):e for e in B[d]}
    if set(a)!=set(b):
        print('\n#',d[:24],'|',src[d][:300].replace('\n',' '))
        for k in sorted(set(a)|set(b)):
            e=a.get(k) or b.get(k); w='A+B' if k in a and k in b else ('A' if k in a else 'B')
            print(f"   {w:3} [{e['teks']}] uji={e['uji']} ragu={e['ragu']}")
