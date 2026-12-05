import json,re
exec(open('match.py').read().split('out={}')[0])
o=json.load(open('match.json'))
for rid,x in o.items():
    top=x['cands'][0][0] if x['cands'] else 0
    if top>=0.8: continue
    ten=x['ten']; toks=set(norm(ten))-STOP
    # also use other Shopee titles in group
    titles=[ten]+[t.split('—',1)[1].strip() for t in x['tin'].split(' / ') if '—' in t][:3]
    cands={c[1]:tuple(c) for c in x['cands']}
    for t in titles:
        mw=[w for w in re.findall(r'\w+',t,re.U) if not w.isdigit() and norm(w) and norm(w)[0] not in STOP]
        for i in range(min(4,len(mw)-1)):
            for c in tim(' '.join(mw[i:i+2])):
                ct=set(norm(c['ten']))-STOP
                s=round(len(toks&ct)/max(1,len(toks)),2)
                if c['ma'] not in cands or cands[c['ma']][0]<s: cands[c['ma']]=(s,c['ma'],c['ten'][:80],c.get('trang_thai'),c.get('ton'))
    x['cands']=sorted(cands.values(),key=lambda c:(c[0],str(c[1])),reverse=True)[:12]
json.dump(o,open('match.json','w'),ensure_ascii=False,indent=0)
import collections;b=collections.Counter()
for x in o.values():
  t=x['cands'][0][0] if x['cands'] else 0
  b['>=0.8' if t>=.8 else '0.5-0.8' if t>=.5 else '<0.5' if x['cands'] else 'none']+=1
print(b)
