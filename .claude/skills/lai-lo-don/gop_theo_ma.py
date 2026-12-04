"""Gộp đơn lỗ / lãi thấp theo mã từ kết quả lai_lo_theo_don kieu=danh_sach.
import signal; signal.signal(signal.SIGPIPE, signal.SIG_DFL)
Dùng: python3 gop_theo_ma.py <file1.json> [file2.json ...] [--nguong 0.10]
In: mỗi mã -> số đơn lỗ, số đơn lãi thấp, tổng lãi các đơn đó, DT TB/đơn, % đơn chỉ có 1 mã."""
import json, sys, re, collections
args = sys.argv[1:]; nguong = 0.10
if '--nguong' in args:
    i = args.index('--nguong'); nguong = float(args[i+1]); del args[i:i+2]
don = []
for f in args:
    d = json.load(open(f, encoding='utf-8'))
    don += d.get('don', [])
xau = [x for x in don if not x.get('hoan_ca') and (x['lai'] < 0 or (x['ty_le_lai'] is not None and x['ty_le_lai'] < nguong))]
agg = collections.defaultdict(lambda: {'lo':0,'thap':0,'lai':0,'dt':0,'n':0,'don_1ma':0,'thieu_gv':0,'shop':set()})
for x in xau:
    mas = [m.split('×')[0] for m in re.split(r'[,;] *', x['san_pham'] or '') if m]
    for m in set(mas):
        a = agg[m]; a['n'] += 1; a['lai'] += x['lai']; a['dt'] += x['doanh_thu']; a['shop'].add(x['shop'])
        a['lo' if x['lai'] < 0 else 'thap'] += 1
        a['don_1ma'] += len(set(mas)) == 1; a['thieu_gv'] += x['thieu_gv']
print(f"Tổng đơn đọc: {len(don)} | đơn lỗ hoặc lãi < {nguong:.0%}: {len(xau)}")
print("ma | so_don | lo | lai_thap | tong_lai | DT_TB_don | don_chi_1_ma | thieu_gv | shop")
for m, a in sorted(agg.items(), key=lambda kv: -kv[1]['n'])[:40]:
    print(f"{m} | {a['n']} | {a['lo']} | {a['thap']} | {a['lai']:,} | {a['dt']//a['n']:,} | {a['don_1ma']} | {a['thieu_gv']} | {','.join(sorted(a['shop']))}")
