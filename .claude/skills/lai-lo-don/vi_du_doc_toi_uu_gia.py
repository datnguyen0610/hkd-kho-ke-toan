import sys, os
sys.path.insert(0, '/home/user/hkd-kho-ke-toan/.claude/skills/lai-lo-don')
from lark_bang import *
src=open('/home/user/hkd-kho-ke-toan/.claude/skills/lai-lo-don/giam_gia_von.py',encoding='utf-8').read().split('out=[]')[0]; ns={}; exec(src,ns); R=ns['R']
ten={"TNL-EIG-DD":"Túi rác EIG Đại (kg)","LNH-700VU":"Ly vuông 700ml","XY150G":"Hộp PET oval 450ml","HM-MNR26x24":"Hộp mica 3CT 26x24","E1413-N":"Hộp kraft E1413 nâu","HGK-750ml-KN":"Tô kraft 750ml (combo)","TNL-EIG-DV":"Túi rác EIG Vừa (kg)","DC-2018W":"Máy đánh bọt UNIBLEND","4OZ":"Hũ xốt 4oz (lốc 50)","HSC-S120":"Hũ sữa chua 120ml","NHOM-CNBS":"Hộp nhôm CN 200ml bò sữa","PC-CNDTR2.5":"Ca đánh trứng 2,5L","NHOM-TH":"Cốc nhôm 125ml hồng","LNH-500VU":"Ly vuông 500ml","XY583":"Hộp PET tròn 150ml","E1413-T":"Hộp kraft E1413 trắng","NL-BKC13":"Bột mì Baker Choice 13","PC-BLX2":"Bình lắc lò xo 2 đầu","TNL-EIG-DCD":"Túi rác EIG Cực đại (kg)","PC-BN5L-N":"Bình nước nâu 5L","HM-MNR30x34":"Hộp mica 3CT 30x34","HGK-1000ml-KN":"Tô kraft 1000ml (combo)","TD-020":"Đĩa giấy CN (túi 200)","NHOM-CNXM":"Hộp nhôm CN 200ml mint","HM-MNR22x18":"Hộp mica 3CT 22x18","FLAN2-VP":"Hũ flan 60ml","NHOM-TV":"Cốc nhôm 125ml vàng","NHOM-TXM":"Cốc nhôm 125ml mint","PC-BN2L4-N":"Bình nước nâu 2,4L","HM-MNR22x24":"Hộp mica 3CT 22x24","E1413-H":"Hộp kraft E1413 caro hồng","TNL-TTS-1L":"Túi xốp 1 ly ngang","D8-T":"Cup mềm D8 trắng","ND7545":"Cốc flan 140ml","PC-PHIN500":"Phin nhôm 500g","TNL-EIG-DT":"Túi rác EIG Tiểu (kg)","E1685-N-CN":"Hộp kraft E1685 nâu","NL-BKC8":"Bột mì Baker Choice 8","F70":"Hộp oval F70 đế đen","B10-CN":"Hộp PET vuông B10-8"}
huong={"DC-2018W":"Tăng giá","PC-PHIN500":"Tăng giá","NL-BKC13":"Tăng giá","NL-BKC8":"Tăng giá","PC-BLX2":"Tăng giá","TNL-TTS-1L":"Tăng giá + hỏi NCC","TNL-EIG-DD":"Đàm phán GV trước","TNL-EIG-DV":"Đàm phán GV trước","TNL-EIG-DCD":"Đàm phán GV trước","TNL-EIG-DT":"Đàm phán GV trước","LNH-700VU":"Đàm phán GV trước","NHOM-CNBS":"Đàm phán GV trước","FLAN2-VP":"Tăng giá hoặc GV"}
n=lambda x:f"{x:,.0f}".replace(",",".")
pc=lambda x:f"{x*100:.1f}%".replace(".",",")
rows=[]
for m,q,r,c,f in R:
    p=r/q; uc=c/q; fr=f/r; mg=(r-c-f)/r
    p20=uc/(1-fr-.20); p25=uc/(1-fr-.25); g20=max(0,1-(r-f-.2*r)/c)
    rows.append(dict(m=m,r=r,mg=mg,fr=fr,p=p,uc=uc,p20=p20,p25=p25,g20=g20))
rows.sort(key=lambda x:x['mg'])
H=["Mã","Tên","Doanh số 7 ngày","Lãi hiện tại","Phí sàn","Giá vốn/đv","Giá TB/đv hiện tại","Giá để lãi 20%","% tăng","Giá để lãi 25%","Hoặc giảm GV (lãi 20%)","Hướng đề xuất","Quyết định của anh"]
A=[H];B=[H];OK=[["Mã","Tên","Doanh số 7 ngày","Lãi hiện tại","Giá TB/đv","Ghi chú"]]
for x in rows:
    line=[x['m'],ten.get(x['m'],''),n(x['r']),pc(x['mg']),pc(x['fr']),n(x['uc']),n(x['p']),n(max(x['p'],x['p20'])),"+"+pc(max(0,x['p20']/x['p']-1)),n(max(x['p'],x['p25'])),"−"+pc(x['g20']),huong.get(x['m'],"Tăng giá nhẹ"),""]
    if x['mg']<.16: A.append(line)
    elif x['mg']<.20: B.append(line)
    else: OK.append([x['m'],ten.get(x['m'],''),n(x['r']),pc(x['mg']),n(x['p']),"Đã đạt ≥20%" if x['mg']<.25 else "Lãi tốt ≥25%"])
doc=doc_moi("Tối ưu giá – top 40 mã bán chạy (lãi mục tiêu 20%)")
k=[]
k+=chu("Số liệu 7 ngày 28/11–04/12/2026 (ngày giao thành công), 3 shop cộng lại, lấy lúc 04/12 11:41. Lãi = doanh thu − giá vốn (giá nhập gần nhất, gồm VAT 8%) − phí sàn; CHƯA trừ quảng cáo, chi phí hoàn, chi phí cố định.")
k+=chu("Cách tính: Giá để lãi X% = Giá vốn/đv ÷ (1 − phí sàn% − X%). 'Giá TB/đv' là giá THỰC THU trung bình mỗi đơn vị Nhanh (cái / kg / bịch / lốc) sau voucher, không phải giá niêm yết. Phí sàn có phần cố định theo đơn → giá đề xuất là ước tính ±1–2%. Cột 'Quyết định của anh' để anh ghi.")
k+=tieu_de("A. Lãi dưới 16% – cần tăng giá 9–18% (hoặc giảm giá vốn)")
k+=[bang(A)]
k+=tieu_de("B. Lãi 16–20% – chỉ cần tăng 0,5–6%")
k+=[bang(B)]
k+=tieu_de("C. Đã lãi ≥ 20% – giữ giá")
k+=[bang(OK)]
k+=tieu_de("Lưu ý")
k+=gach("Tăng giá có thể giảm số đơn – chưa đo được độ nhạy giá; nên tăng thử từng nhóm rồi theo dõi 7 ngày.")
k+=gach("Tô kraft 750/1000ml bán chủ yếu trong combo → lãi là số phân bổ, chỉ tham khảo.")
k+=gach("Đổi giá thuộc Marketing + anh duyệt; hệ thống không tự sửa giá trên Nhanh/Shopee.")
print(len(A)-1,len(B)-1,len(OK)-1)
if them_khoi(doc,k): print("OK",doc, chuyen_chu(doc))
