"""Giá bán mục tiêu để đạt lãi X% sau phí sàn, giữ giá vốn. Dùng dữ liệu R trong giam_gia_von.py.
P* = GV/đv ÷ (1 − phí sàn% − mục tiêu). Phí sàn coi như tỷ lệ % theo giá (thực tế 1 phần phí cố định/đơn → ước tính)."""
import importlib.util, sys, os
spec=importlib.util.spec_from_file_location('g',os.path.join(os.path.dirname(__file__),'giam_gia_von.py'))
src=open(spec.origin,encoding='utf-8').read().split('out=[]')[0]; ns={}; exec(src,ns); R=ns['R']
rows=[]
for m,q,r,c,f in R:
    p=r/q; uc=c/q; fr=f/r; mg=(r-c-f)/r
    p20=uc/(1-fr-.20); p25=uc/(1-fr-.25)
    rows.append((m,r,mg,fr,p,p20,p25))
for m,r,mg,fr,p,p20,p25 in sorted(rows,key=lambda x:x[2]):
    t20=max(0,p20/p-1); t25=max(0,p25/p-1)
    print(f"{m:14s}|{r/1e6:5.2f}|{mg:5.1%}|{fr:5.1%}|{p:10,.0f}|{max(p,p20):10,.0f}|{t20:5.1%}|{max(p,p25):10,.0f}|{t25:5.1%}")
