import json, re, unicodedata, urllib.request, urllib.parse, collections, sys
R=json.load(open('rec.json'))
def v(r,k):
    x=r['fields'].get(k)
    if isinstance(x,list): return ' '.join(i.get('text',str(i)) if isinstance(i,dict) else str(i) for i in x)
    return x or ''
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn').replace('đ','d')
    return re.findall(r'[a-z0-9]+',s)
STOP=set('va cho dung de cua co cac nhieu loai mau size lam banh tien loi dung 1 lan hang shop me tra baking ndg nguyen duong sap bao bi kem nap trong suot cao cap gia si le set cai chiec'.split())
cache={}
def tim(q):
    if q in cache: return cache[q]
    u='https://ndg-sync.ndg-ai.workers.dev/nao/san-pham?'+urllib.parse.urlencode({'tim':q})
    try: d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'user-agent':'curl/8'}),timeout=30).read())
    except Exception as e: d={'ung_vien':[]}
    cache[q]=d.get('ung_vien',[]); return cache[q]
def ma(m):
    u='https://ndg-sync.ndg-ai.workers.dev/nao/san-pham?'+urllib.parse.urlencode({'ma':m})
    try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'user-agent':'curl/8'}),timeout=30).read())
    except: return {}
out={}
todo=[r for r in R if v(r,'Ghép mã')!='Đã ghép (từ đơn bán)']
for i,r in enumerate(todo):
    ten=v(r,'Tên chuẩn'); goi=v(r,'Gợi ý mã (máy)')
    words=[w for w in re.findall(r'\w+',ten,re.U)]
    toks=set(norm(ten))-STOP
    qs=set()
    # codes in name e.g. H47, W250, E1685, XY902
    for c in re.findall(r'\b([A-Z]{1,4}\d{2,5}[A-Z0-9-]*)\b',ten): qs.add(c)
    for c in re.findall(r'^(\S+)\s+—',goi,re.M): qs.add(c)
    # phrase queries: first 2-3 meaningful words with diacritics
    mw=[w for w in words if not w.isdigit() and norm(w) and norm(w)[0] not in STOP]
    if len(mw)>=3: qs.add(' '.join(mw[:3]))
    if len(mw)>=2: qs.add(' '.join(mw[:2]))
    cands={}
    for q in qs:
        for c in tim(q): cands[c['ma']]=c
    sc=[]
    for m,c in cands.items():
        ct=set(norm(c['ten']))-STOP
        s=len(toks&ct)/max(1,len(toks))
        codes=set(norm(' '.join(re.findall(r'\b[A-Z]{1,4}\d{2,5}\w*',ten))))
        if codes and codes & (set(norm(c['ten']))|set(norm(m))): s+=0.5
        sc.append((round(s,2),m,c['ten'][:80],c.get('trang_thai'),c.get('ton')))
    sc.sort(reverse=True)
    out[r['record_id']]={'nhom':v(r,'Nhóm'),'shop':v(r,'Shop'),'ten':ten,'ghep':v(r,'Ghép mã'),'goi_y':goi,'tin':v(r,'Tin Shopee')[:600],'cands':sc[:12]}
    if i%20==0: print(i,file=sys.stderr)
json.dump(out,open('match.json','w'),ensure_ascii=False,indent=0)
