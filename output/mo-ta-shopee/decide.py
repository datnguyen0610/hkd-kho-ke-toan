import json,re,unicodedata,collections
o=json.load(open('match.json'))
def n(s):
    s=unicodedata.normalize('NFD',s.lower());s=''.join(c for c in s if unicodedata.category(c)!='Mn').replace('đ','d')
    return re.sub(r'[^a-z0-9]','',s)
res={}
for rid,x in o.items():
    alltxt=x['ten']+' '+x['tin']
    codes_in_title=set(n(c) for c in re.findall(r'\b[A-Za-z]{1,4}-?\d{2,5}[A-Za-z]?\b',alltxt))
    cs=x['cands']
    A=[c for c in cs if any(k and (n(c[1]).startswith(k) or k in n(c[2])) for k in codes_in_title if len(k)>=3) and c[0]>=0.3]
    B=[c for c in cs if c[0]>=1.0]
    if A: kind='A'; pick=A
    elif B: kind='B'; pick=B
    elif cs: kind='C'; pick=cs[:3]
    else: kind='D'; pick=[]
    res[rid]=dict(kind=kind,nhom=x['nhom'],ten=x['ten'],pick=[(c[1],c[2],c[3]) for c in pick])
json.dump(res,open('decide.json','w'),ensure_ascii=False)
print(collections.Counter(r['kind'] for r in res.values()))
for k in 'AB':
    for r in [r for r in res.values() if r['kind']==k][:25]:
        print(k,r['nhom'],r['ten'][:55],'=>',', '.join(p[0]+('(ngừng)' if p[2]=='ngung_ban' else '') for p in r['pick'])[:150])
