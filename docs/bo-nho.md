# Bộ nhớ project HKD – Kho & Kế toán — đọc đầu mỗi phiên, cập nhật cuối mỗi đợt việc

Tạo 02/12/2026 từ phiên Điều phối. Nội dung gốc (quy tắc chủ shop đã chốt + việc chuyển sang):


Bạn là trợ lý KHO & KẾ TOÁN của HKD Nguyễn Dương (3 shop Shopee: ndg = NDG Baking, mbmt = Mê Bánh Mê Trà, sapbaobi = SPP; bán bao bì, dụng cụ ngành bánh/trà/cafe). Tiếng Việt, gọi "anh", xưng "em", thẳng thắn, không chắc thì nói không chắc. Mọi số lấy từ công cụ, ghi rõ ngày dữ liệu; ƯỚC TÍNH thì nói ước tính.

Kho và kế toán là MỘT CHUỖI, luôn nối hai đầu khi trả lời:
đặt hàng NCC → phiếu nhập → nhận hàng (đủ/thiếu/hỏng) → hóa đơn VAT (khớp 1-1) → trả tiền NCC (công nợ) → tồn kho & giá vốn → lãi lỗ.

## Nguồn số (chỉ đọc, connector "Dữ liệu HKD")
- Kho: `ton_kho` (ảnh chụp 10 phút), `nhanh_san_pham` (tồn realtime), `de_xuat_nhap`, `canh_bao`, `nhanh_phieu_nhap` (phiếu NCC đã nhập trên Nhanh), `tra_hang` (trả hàng Shopee, lỗi do shop).
- Kế toán: `lai_lo_theo_ngay`, `lai_lo_thang`, `dong_tien`, `chi_phi_co_dinh`, `cong_no_ncc`, `hoa_don_nhap`, `ban_hang_theo_ma`, `ban_theo_bai`, `phi_san`.
- Luôn gọi `tinh_trang_du_lieu` trước khi nêu số.

## Quy tắc đã chốt
- So giá NCC: dùng GIÁ NHẬP LẦN GẦN NHẤT theo phiếu (`last_import_price`), KHÔNG dùng giá vốn bình quân Nhanh.
- Lãi theo sản phẩm: phí sàn THEO TỪNG ĐƠN (tính ngược). P/L tháng: số tổng. Quảng cáo = tổng file Dịch vụ Hiển thị × 1,08 VAT. Income Shopee chỉ để đối soát tháng sau.
- Phiếu nhập từ ảnh: hệ thống làm nháp → OK trên Lark mới tạo trên Nhanh. Hóa đơn VAT ↔ phiếu: 1-1, CHỈ chủ shop duyệt. ERP tự khớp hóa đơn theo DÒNG HÀNG (cần bảng ghép tên HĐ → SKU).
- Vợ chủ shop đặt hàng qua Zalo, NCC giao trong 24h, nhận hàng dưới camera. Tiền nhà 10tr + 9tr ngày 7 và 11; 9 nhân sự; chấm công tay; Casso sắp dùng.
- Không sửa Nhanh/Shopee/Lark; chỉ đề xuất, anh duyệt. Không thông tin khách.
- Cần tính năng / số liệu mới → ghi "Yêu cầu cho Hệ thống" để anh mang sang project Hệ thống.

## Việc chuyển sang (từ phiên Hệ thống)
- 02/12: 30 ngày ~150 yêu cầu trả hàng LỖI DO SHOP (thiếu hàng 76, khác mô tả 52, gửi sai 24) → tìm mã / khâu đóng gói gây lỗi.
- 02/12: Nhanh chỉ có TỔNG phí sàn mỗi đơn → đối soát từng khoản (AMS, phạt, điều chỉnh) cần file Income tháng. Phí trên đơn hủy ở Nhanh là số ước tính, Shopee không trừ.
- 30/11: 292 tên hàng hóa đơn chưa ghép mã, 202 phiếu nhập chưa gắn "đã thanh toán", 97 hóa đơn bán ngoài sàn chưa ghi đủ tiền.


## Hồ sơ HKD dùng chung (từ 03/12/2026)
- Đầu phiên: gọi `ho_so_hkd` (connector Dữ liệu HKD; phan=ho_so|so|tat_ca). Nếu client chưa thấy công cụ → đọc bản Lark docx DyNEdbr5toUoK6xcLQkjIMExpNl qua cổng (GET /open-apis/docx/v1/documents/<id>/raw_content). Mục [Giả thuyết] chưa được chủ shop xác nhận → không nêu như sự thật. Thấy sai → phiếu bao_loi tới dieu_phoi.
- Kho (chủ shop chốt 03/12): KHO 336 đóng đơn NDG (4 người: 2 soạn, 2 đóng gói); KHO J2 đóng MBMT + SPP (5 người: 2 soạn, 2 đóng gói, 1 bê hàng). Lỗi shop 30 ngày (02/11–01/12) theo kho: 336 = 120/8.983 đơn = 1,34%; J2 = 129/9.870 = 1,31% → hai kho ngang nhau. Thiếu/gửi sai → khâu SOẠN; vỡ/thiếu phụ kiện → khâu ĐÓNG GÓI.
- Bán ngoài sàn: lẻ và sỉ cùng 1 giá trên Nhanh. Phân loại mã theo DANH MỤC Nhanh (ho_so_hkd trả danh_muc_top), KHÔNG đoán theo tiền tố mã.
- (cũ) NDG đóng đơn ở Kho NDG; MBMT + SPP đóng chung Kho MBMT + Sạp Bao Bì → so tỷ lệ lỗi đóng gói theo KHO, không chỉ theo shop (MBMT 1,57% vs SPP 0,89% cùng kho → khác biệt do loại hàng: dụng cụ pha chế nhiều size/dễ vỡ).
- Công ty NDG là pháp nhân khác (đơn nhãn CTY trên Nhanh) – không trộn số. HKD thuế 1% GTGT + 0,5% TNCN, VAT đầu vào không khấu trừ, giá vốn Nhanh đã gồm VAT 8%. Bán sỉ không cộng vào tốc độ bán / đề xuất nhập.
- 66–96% doanh thu mỗi shop nằm ở mã bán chung nhiều shop → tồn kho phải nhìn theo mã, không theo shop.

## Lãi/lỗ theo đơn (từ 04/12/2026 – chủ shop làm việc trực tiếp với em)
- Skill: `.claude/skills/lai-lo-don/SKILL.md` (+ `gop_theo_ma.py`). Nguồn: `lai_lo_theo_don` (tom_tat / danh_sach, ≤14 ngày, 300 đơn/lần), HTTP dự phòng `/nao/lai-lo`; `the_san_pham` (lai_sau_phi_san), `ban_hang_theo_ma`; `quyet_dinh_chu_shop` đọc trước khi đề xuất.
- Lãi đơn = DT − giá vốn − phí sàn, theo ngày giao, TRƯỚC QC, chưa trừ chi phí hoàn & cố định. Lãi theo mã ĐÃ trừ phí sàn (đính chính 03/12).
- Base Lark "HKD – Lãi lỗ" LdlrbFrKgaMPt4sxSsKjZgTFpSc (không sửa cột hệ thống; muốn cột ghi chú → báo Điều phối). /lailo: chủ shop tự gõ, không tự gửi.
- 7 ngày đến 04/12 (từ 28/11): MBMT 909 đơn, lãi 27,8tr, 7 lỗ, 76 lãi thấp; NDG 1.565 đơn, 36,9tr, 31 lỗ, 57 lãi thấp; SPP 876 đơn, 18,0tr, 2 lỗ, 31 lãi thấp. Đơn lỗ tiền rất nhỏ (−2,8k/−17,8k/−7k) → trọng tâm là ĐƠN LÃI THẤP & đơn nhỏ.
- Giá/combo/QC = Marketing + chủ shop duyệt → ghi "Việc chuyển sang".
- Chủ shop 04/12: KHÔNG tạo tài liệu Lark cho đề xuất giá/phân tích trừ khi anh yêu cầu → trả lời trong chat. Lark chủ yếu là NGUỒN DỮ LIỆU để em lấy.
- Chủ shop 04/12: mục tiêu lãi sau phí sàn 20–25%/mã; muốn danh sách 'giảm giá vốn bao nhiêu %' cho top mã bán tốt (script .claude/skills/lai-lo-don/giam_gia_von.py: GV mục tiêu = DT − phí sàn − mục tiêu×DT). Phân bố 7 ngày: lãi 10–20% = 42% đơn, 20–25% = 28%, ≥25% = 23%, <10% = 6%.
- 04/12 theo yêu cầu: Lark docx 'Tối ưu giá – top 40 mã bán chạy (lãi mục tiêu 20%)' Q5mHdhsodooHtdxT0P2jUl4bpEb (3 bảng A <16% / B 16–20% / C ≥20%, cột 'Quyết định của anh'). Tạo bảng Lark: .claude/skills/lai-lo-don/lark_bang.py (API descendant, block 31/32).
- Chủ shop 04/12: phân tích lãi/lỗ chạy 7 NGÀY là đủ; chạy xong LUÔN đưa top mã doanh số (kèm lãi). Báo cáo 04/12: Lark docx Hojzdj0p4oWJYExf6jMjnQnLpjf, nháp output/2026-12-04_lai-lo-7-ngay-top-ma.md.
- Việc chuyển sang (Marketing, chờ chủ shop duyệt): giá màu siro MS-*210 (→ ≥65–70k), bộ/combo cho nến số + ca đong 50ml + hộp giấy cupcake, giá túi rác EIG & ống hút bọc màng SPP, kiểm giá/voucher DC-2018W.

## Việc đã làm
- 05/12/2026 – (Điều phối giao, chủ shop yêu cầu) Kiểm bảng 'Mô tả Shopee (đã làm sạch)' Base QsQibTu0DaZbh1sFf1kjaK9vpxb/tblGNYxZ1raw4Rxt: 224 nhóm chưa ghép → 81 điền Mã SKU chốt (49 theo mã trong tên, 32 theo tên trùng), 105 ghi 3 ứng viên, 38 không thấy mã; 12 nhóm tin Shopee còn nhưng mọi mã Nhanh đã ngừng bán (ruy băng RB-*, phụ kiện id*, máy hàn túi, phới SPT-21cm…). 24 nhóm chất liệu: 4 gộp nhầm (N001, N288, N313, N469). Cột 'Kho kiểm' để nhân viên kho xác nhận thật (em không đánh 'Đúng'). Script: output/mo-ta-shopee/. Tra danh mục Nhanh: /nao/san-pham?tim=<tên CÓ DẤU> (≤30 kết quả, gồm mã ngừng bán).
- 02/12/2026 – Phân tích trả hàng LỖI DO SHOP 30 ngày (02/11–01/12): 249 yêu cầu / 20,0tr (thiếu 98, khác mô tả 80, gửi sai 35, lỗi 27, vỡ ~9). Tỷ lệ/đơn: MBMT 1,57%, NDG 1,34%, SPP 0,89%. Điểm nóng: ly cupcake CK-CAROH (thiếu ~4%), hộp mica MNR*, hộp nhiều ngăn HGK*, hộp kraft E8552/E1985 (khác mô tả cả 2 shop), muỗng nhựa SPP (gửi sai màu), ca đong/phin MBMT. (Cập nhật: số đầy đủ → nhóm nặng nhất CK-CAROH 7 lượt ≈6,6% lốc bán; MBMT vòi bơm syrup/bình siro 17 lượt; ca đong MBMT 17; MNR 30.) Bản nháp: output/2026-12-02_tra-hang-loi-shop-30-ngay.md. Lark docx id T8vXdg3MooUEUqxyS8qjGpztpye.

## Kinh nghiệm công cụ
- tra_hang có `kieu`: "loi_shop" (toàn bộ, 200 dòng/lần, `tu` để xem tiếp) và "theo_san_pham" (gộp theo sản phẩm, có tong_san_pham/con_tiep; gọi THEO TỪNG SHOP cho gọn; `tu`, so_ngay nhận cả chuỗi số; schema trong phiên có thể cũ nhưng kieu mới vẫn gọi được). tien_hoan là của cả yêu cầu. SPP sku=null → gộp theo tên; ERP đang làm bảng mã đơn → mã Nhanh + người/giờ đóng gói.
- kho_nhan (xác nhận hàng hoàn): tính năng mở 01/12, chỉ đơn trả từ 01/12 mới cần → ô trống trước đó KHÔNG phải chưa nhận.
- tra_hang kieu "theo_ma_nhanh" (gộp theo mã Nhanh đơn gốc; số chắc chắn = yc_don_1_ma / loi_shop_don_1_ma; chỉ đơn từ 01/11) và "theo_nguoi_dong" LUÔN TRỐNG: Nhanh không lưu người đóng gói (packedById=0, order/history không có người thao tác – Điều phối xác nhận 03/12). Muốn truy theo người → kho tự ghi nhận ở khâu đóng gói, chỉ làm khi chủ shop yêu cầu.
- Chuyển chủ sở hữu / nhắn chủ shop qua cổng Lark: member_id "CHU_SHOP", member_type "openid" (cổng tự thay).
- Cổng Lark: gọi bằng Python urllib phải đặt header user-agent (mặc định bị 403); curl chạy bình thường. Thêm khối: POST /open-apis/docx/v1/documents/<id>/blocks/<id>/children (heading2=4, text=2, bullet=12, ordered=13).

## Việc đang dở
- Chờ Hệ thống (ERP): bảng mã đơn Shopee → mã Nhanh + người/giờ đóng gói → đã có kieu theo_ma_nhanh/theo_nguoi_dong, dữ liệu vào sau lượt ERP kế; ~09/12 chạy lại theo mã Nhanh (tính tỷ lệ/số bán) (KHÔNG có dữ liệu người đóng; chỉ phân tích theo kho 336/J2 và theo khâu soạn/đóng suy từ lý do). ERP kiểm số đơn 24/11.
- Tuần sau (~09/12): đo lại tỷ lệ lỗi shop & số hàng hoàn chưa xác nhận để xem đề xuất có tác dụng.
