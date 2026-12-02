# Trả hàng LỖI DO SHOP 30 ngày (02/11–01/12/2026) – phân tích khâu đóng gói

## CẬP NHẬT 02/12 (sau khi Hệ thống mở dữ liệu đầy đủ) – đọc phần này trước
- Đã kiểm lại phần bị cắt (bản đầy đủ 363 dòng sản phẩm: NDG 177, MBMT 147, SPP 39): phần đuôi chỉ là sản phẩm 0 lỗi shop, số lỗi NDG (143) và SPP (37) khớp tuyệt đối → xếp hạng trên KHÔNG đổi.
- SỬA mục "400 hàng hoàn chưa xác nhận": tính năng xác nhận hàng hoàn mới mở 01/12, chỉ đơn trả tạo từ 01/12 mới cần xác nhận. Ô trống KHÔNG có nghĩa là kho chưa nhận hàng. Bỏ kết luận rủi ro đó.
- Đã có bảng gộp theo sản phẩm cho TOÀN BỘ 30 ngày (300 dòng sản phẩm; yêu cầu nhiều món thì mỗi món tính 1 lần → tổng 291 lượt lỗi shop). Xếp nhóm hàng theo số lượt lỗi shop:
- Hộp/hũ nhựa (XY150G, XY583, B10-8, hũ xốt, hũ flan…): 36 lượt (NDG 19, MBMT 9, SPP 8).
- Hộp mica nắp rời / kèm dây (MNR…): 30 lượt (NDG 22, MBMT 8) – riêng MNR1515 bị 5, HM-MNR28x35 bị 3.
- Muỗng/nĩa nhựa: 25 lượt (SPP 10, NDG 10, MBMT 5) – muỗng nhựa 50-100 SPP bị 5, muỗng bọc nilong nhiều màu bị 3 (gửi sai).
- Ly giấy cupcake (CK-CAROH, CK-CAROXB…): 21 lượt, gần như toàn NDG. **CK-CAROH: 7 lượt lỗi shop / ~106 lốc bán ≈ 6,6% – mã lỗi nặng nhất.**
- Ca đong: 20 lượt (MBMT 17) – ca đong có nắp 4, PC-CD100-KN 3, PC-CD50-KN 3.
- Hộp kraft E8552 / E1985 / E1413: 18 lượt (NDG 13, MBMT 5) – chủ yếu khác mô tả.
- Vòi bơm syrup & bình siro / sữa đặc: 17 lượt, gần như toàn MBMT – vòi bơm syrup Torani/Monin 6, bình siro PC-BINH-TT1.1 5 (vỡ, lỗi, thiếu), bình Matsu 3. → **nhóm mới phát hiện, mẫu 40 dòng trước đó không thấy rõ.**
- Ly nhựa PP/PET: 16 lượt (SPP 8, MBMT 5, NDG 3) – chủ yếu khác mô tả ("loại dày", dung tích).
- Hộp nhiều ngăn HGK: 12 lượt; shaker/dụng cụ pha chế: 10 (MBMT); phin cafe: 3.
- Thứ tự ưu tiên sửa (đổi so với bản đầu): 1) CK-CAROH đếm/cân lốc; 2) nhóm MNR dán nhãn size + nhớ bỏ dây; 3) MBMT vòi bơm & bình siro: kiểm hàng NCC khi nhập + chèn lót chống vỡ; 4) ca đong MBMT nhãn dung tích; 5) muỗng SPP đúng màu; 6) sửa mô tả hộp kraft & ly PP/PET.
- Phần dưới là bản phân tích đầu (dựa trên mẫu 114 yêu cầu gần nhất); kết luận về khâu đóng gói vẫn giữ.

Nguồn: connector Dữ liệu HKD, công cụ tra_hang (so_ngay=30) + lai_lo_theo_ngay + ban_hang_theo_ma. Dữ liệu lúc 02/12/2026 11:11 (giờ VN). Không có thông tin khách.

## 1. Kết luận nhanh
- 30 ngày: 658 yêu cầu trả hàng/hoàn tiền, 49,9tr. Trong đó LỖI DO SHOP 249 yêu cầu, 20,0tr (38% số yêu cầu, 40% tiền).
- Lý do lỗi shop: Thiếu hàng 98 (6,6tr) · Khác mô tả 80 (7,0tr) · Gửi sai 35 (3,3tr) · Hàng lỗi/không hoạt động 27 (2,7tr) · Bể vỡ ~9.
- Thiếu hàng + gửi sai = 133 yêu cầu (53%) → đây là lỗi KHÂU NHẶT & ĐÓNG GÓI, sửa được ngay bằng quy trình. Khác mô tả 80 → phần lớn là lỗi LISTING (ảnh/tên/size) + chọn sai phân loại, không chỉ do kho.
- Shop tỷ lệ lỗi cao nhất: MBMT 1,57% đơn; NDG 1,34%; SPP 0,89% (lỗi shop / đơn thành công 30 ngày, ước tính).
- 400 yêu cầu có trả hàng về kho nhưng CHƯA có xác nhận thủ kho nhận hàng trên Nhanh (kho_nhan trống 100%) → rủi ro mất hàng hoàn, tồn kho sai.

## 2. Theo shop
- NDG: 327 yêu cầu (20,1tr); lỗi shop 120 (8,1tr) / 8.983 đơn = 1,34%. Thiếu 57, khác mô tả 34, gửi sai 15, lỗi 11, bể ~3. → NDG chủ yếu THIẾU HÀNG.
- MBMT: 231 yêu cầu (21,9tr); lỗi shop 95 (9,4tr) / 6.066 đơn = 1,57%. Khác mô tả 36, thiếu 28, lỗi 16, gửi sai 9, bể vỡ 6. → MBMT chủ yếu KHÁC MÔ TẢ + hàng lỗi/vỡ (dụng cụ pha chế, thủy tinh).
- SPP (sapbaobi): 100 yêu cầu (7,9tr); lỗi shop 34 (2,5tr) / 3.804 đơn = 0,89%. Thiếu 13, gửi sai 11, khác mô tả 10. → SPP tỷ lệ GỬI SAI cao nhất (11/34 = 32%).

## 3. Mã / nhóm hàng bị nhiều nhất (mẫu 114/249 yêu cầu gần nhất – xem giới hạn ở mục 6)
NDG (40 yêu cầu gần nhất):
- Ly giấy cupcake (CK-CAROH, CK-CAROXL, CK-CN): 6 yêu cầu, TẤT CẢ là thiếu hàng. Riêng CK-CAROH 4 yêu cầu / ~106 lốc bán trong 30 ngày ≈ 4% → bất thường. Nghi: lốc 50 ly bị đếm thiếu / NCC đóng lốc thiếu, hoặc khách hiểu "lốc 50" nhưng nhận ít hơn.
- Hộp mica nắp rời tặng dây (MNR1515, MNR1816, MNR2218, MNR2231, MNR2631, HM-MNR28x35): 7 yêu cầu (khác mô tả 3, lỗi 2, sai 1, thiếu 1). Nhiều size gần nhau → dễ lấy nhầm size; "tặng kèm dây" dễ quên bỏ dây.
- Hộp giấy nhiều ngăn nắp mica (HGK-4N, HGK-9N, mẫu Tulip): 5 yêu cầu (khác mô tả 3, sai 1, thiếu 1) → nhầm 4/6/9 ngăn.
- Hộp kraft E8552 / E1985: 4 yêu cầu, toàn khác mô tả → nghi ảnh/kích thước listing không khớp hàng thật (cũng gặp ở MBMT 3 lần → cùng mã, 2 shop → lỗi gốc ở mô tả sản phẩm).
- Nến số (NE-014/016/020), bột mì BKC11, nĩa DNN-TS: mỗi loại 2 thiếu hàng. Cốc nhôm NHOM-TTBS / NHOM-TD: 2 gửi sai (nhầm phân loại).
MBMT (40 yêu cầu gần nhất):
- Hộp nhựa đựng bánh (XY150G, XY583, XY599, GD2001, H15, B10-8, W590): 7 yêu cầu (khác mô tả 5, thiếu 2). XY583 cũng bị ở NDG và SPP.
- Ca đong (có nắp 300ml–5L, định lượng 50–500ml, thủy tinh): 6 yêu cầu (thiếu 4, sai 1, vỡ 1) → nhiều dung tích, dễ sai/thiếu size.
- Dụng cụ pha chế (shaker, bình siro thủy tinh, bình Matsu, bình bóp, ca đánh sữa, máy đánh trứng): 7 yêu cầu lỗi / vỡ / khác mô tả → chất lượng NCC + chèn lót hàng dễ vỡ.
- Phin cafe nhôm: 3 (khác mô tả 2, sai 1) → nhiều size 20g–500g.
- Hộp mica nhiều ngăn / kèm dây: 4.
SPP (đủ 34/34 yêu cầu):
- Muỗng nhựa (50–100 cái, bọc nilong nhiều màu, muỗng xôi): 8 yêu cầu (sai 5, thiếu 3). Muỗng bọc nilong "nhiều màu tự chọn" bị gửi sai 3 lần → sai màu.
- Ly nhựa (PP sọc, PP trơn loại dày, PET dày, ly vuông, đáy bầu): 7–8 yêu cầu, chủ yếu khác mô tả (5) → "loại dày" / size oz không khớp thực tế.
- Hũ / hộp nhựa (hũ xốt nắp liền, hũ flan, hũ sọc, thố, XY583, B10-8, A03): 9 yêu cầu (sai 3, thiếu 3, khác mô tả 3).
- Túi rác EIG (bán theo kg): 2 thiếu → nghi cân thiếu.

## 4. Đoán khâu có vấn đề (suy luận từ dữ liệu, CHƯA kiểm camera)
1. Đếm/kiểm số lượng hàng bán theo lốc, theo kg, theo bộ (ly cupcake, muỗng, nĩa, nến, túi rác): thiếu hàng tập trung ở hàng nhỏ, số lượng lớn. Khâu: nhặt hàng & kiểm trước khi dán băng keo.
2. Đơn nhiều món: ít nhất 7 yêu cầu thiếu là đơn 2–5 món (VD đơn 5 món dụng cụ pha chế MBMT, đơn 4 món hộp NDG) → thiếu 1 món khi gom. Khâu: không đối chiếu phiếu in với hàng trong thùng.
3. Phân loại nhiều size/màu giống nhau (MNR, HGK 4/6/9 ngăn, cốc nhôm, ca đong, phin, muỗng màu): gửi sai. Khâu: vị trí kệ để các size sát nhau, không có nhãn mã trên kệ/túi.
4. Khác mô tả lặp lại cùng mã ở nhiều shop (E8552/E1985, XY583, ly PP "loại dày"): lỗi LISTING (ảnh, kích thước, độ dày) chứ không phải kho → cần sửa mô tả.
5. Hàng dễ vỡ / máy (thủy tinh, shaker, máy đánh trứng): chèn lót + kiểm tra hàng NCC khi nhập.
6. Nhận hàng hoàn: 400 yêu cầu có trả về nhưng chưa xác nhận trên Nhanh → không biết hàng hoàn về đủ chưa, có nhập lại tồn chưa.

## 5. Đề xuất (anh duyệt)
- Ngay tuần này: (a) Đơn ≥2 món: đọc to từng dòng phiếu + quay rõ trước camera trước khi dán thùng. (b) Hàng lốc/kg: cân kiểm tra trọng lượng lốc chuẩn (VD lốc 50 ly CK-CAROH) thay vì đếm. (c) Dán nhãn SKU to trên kệ cho nhóm MNR, HGK, NHOM, ca đong, phin, muỗng màu.
- Trong 2 tuần: kiểm lại 1 lốc CK-CAROH từ NCC (đếm thật có đủ 50?). Rà mô tả/ảnh E8552, E1985, XY583, ly PP loại dày trên cả 3 shop.
- Thủ kho xác nhận hàng hoàn trên Nhanh hằng ngày; tuần sau em đo lại số "chưa xác nhận".
- Mục tiêu: lỗi shop < 1% đơn mỗi shop (hiện MBMT 1,57%, NDG 1,34%). Nếu đạt: NDG từ 120 xuống ~90, MBMT từ 95 xuống ~61 → bớt ~64 yêu cầu/tháng ≈ 5tr tiền hoàn (ƯỚC TÍNH, tiền TB ~80k/yêu cầu), chưa tính phí ship hoàn và điểm phạt shop.

## 6. Giới hạn số liệu & Yêu cầu cho Hệ thống
- Công cụ tra_hang chỉ trả 40 yêu cầu lỗi shop gần nhất mỗi lần gọi → NDG thấy 40/120, MBMT 40/95, SPP 34/34. Xếp hạng mã ở mục 3 là theo MẪU, chưa đủ toàn bộ 249.
- theo_ly_do chỉ trả 8 lý do đầu → số "bể vỡ" tính bằng phần chênh (~9).
- SPP và nhiều dòng MBMT không có SKU (sku = null) → không gộp chính xác theo mã, không tính được tỷ lệ lỗi / số bán theo mã.
- Không có: nhân viên đóng gói, ngày đóng gói, vị trí kệ, số món/đơn → chưa xác định được người/ca gây lỗi.
- kho_nhan trống với cả 400 yêu cầu có trả về: chưa rõ do thủ kho chưa bấm xác nhận hay hệ thống chưa lấy trường này.
- Số đơn ngày 24/11 của NDG (8) và MBMT (13) thấp bất thường → có thể thiếu dữ liệu ngày đó.
Yêu cầu cho Hệ thống:
1. tra_hang: thêm tham số lấy TOÀN BỘ yêu cầu lỗi shop (hoặc phân trang) + bảng gộp sẵn theo SKU/sản phẩm (số yêu cầu, tiền, lý do) và tỷ lệ = yêu cầu / số lượng bán cùng kỳ.
2. Ghép SKU cho dòng trả hàng sku = null (nhất là SPP) theo item_id/model_id Shopee.
3. Trả đủ mọi lý do (không cắt 8 dòng).
4. Nếu Nhanh có: người đóng gói / thời gian đóng gói của đơn gốc, để tìm ca/người lỗi nhiều.
5. Kiểm trường kho_nhan (xác nhận hàng hoàn về) – đang trống 100%.
