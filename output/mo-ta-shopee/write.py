import json,urllib.request,collections
exec(open('chatlieu_notes.py').read())
R={r['record_id']:r for r in json.load(open('rec.json'))}
D=json.load(open('decide.json'))
def lark(m,p,b=None):
    r=urllib.request.Request("https://ndg-sync.ndg-ai.workers.dev/lark/api",data=json.dumps({"method":m,"path":p,"body":b}).encode(),headers={"content-type":"application/json","user-agent":"curl/8.5.0"})
    return json.loads(urllib.request.urlopen(r).read())
P="[Kho&KT 05/12] "
upd={}; skip=0; stat=collections.Counter(); all_ngung=[]
for rid,d in D.items():
    f=R[rid]['fields']
    if f.get('Mã SKU chốt (kho)') or f.get('Ghi chú kho'): skip+=1; continue
    pk=d['pick']; act=[p for p in pk if p[2]!='ngung_ban']; ng=[p for p in pk if p[2]=='ngung_ban']
    if d['kind'] in 'AB':
        codes=act or ng
        note=P+("Ghép theo MÃ có trong tên tin" if d['kind']=='A' else "Ghép theo TÊN trùng trên Nhanh")+f" ({len(codes)} mã)."
        if ng: note+=" Mã đã NGỪNG BÁN trên Nhanh: "+", ".join(p[0] for p in ng)+"."
        if not act: note+=" TẤT CẢ mã đã ngừng bán nhưng tin Shopee vẫn còn → xem có nên ẩn tin."; all_ngung.append(d['nhom'])
        note+=" Kho xác nhận khi kiểm hàng."
        upd[rid]={"Mã SKU chốt (kho)":", ".join(p[0] for p in codes),"Ghi chú kho":note}
    elif d['kind']=='C':
        upd[rid]={"Ghi chú kho":P+"CHƯA CHẮC – ứng viên gần nhất trên Nhanh: "+"; ".join(f"{p[0]} ({p[1][:50]}{', ngừng bán' if p[2]=='ngung_ban' else ''})" for p in pk)+". Kho chọn mã đúng hoặc báo nếu không có."}
    else:
        upd[rid]={"Ghi chú kho":P+"Không tìm thấy mã nào trên Nhanh theo tên → có thể chưa tạo mã hoặc đặt tên khác. Kho tra/tạo mã."}
    stat[d['kind']]+=1
for rid,r in R.items():
    nh=r['fields'].get('Nhóm'); nh=nh if isinstance(nh,str) else (nh[0]['text'] if nh else '')
    if nh in NOTES:
        kk,note=NOTES[nh]
        u=upd.setdefault(rid,{})
        u["Ghi chú kho"]=(u.get("Ghi chú kho","")+"\n" if u.get("Ghi chú kho") else "")+note
        if kk: u["Kho kiểm"]=kk
        stat['chat_lieu']+=1
print(stat,'skip',skip,'all_ngung',len(all_ngung))
recs=[{"record_id":k,"fields":v} for k,v in upd.items()]
r=lark("POST","/open-apis/bitable/v1/apps/QsQibTu0DaZbh1sFf1kjaK9vpxb/tables/tblGNYxZ1raw4Rxt/records/batch_update",{"records":recs})
print(r.get('code'),r.get('msg'),len(recs))
json.dump({'stat':stat,'all_ngung':all_ngung},open('ketqua.json','w'),ensure_ascii=False)
