---
name: lai-lo-don
description: Phân tích lãi/lỗ theo ĐƠN và theo MÃ (đơn lỗ, đơn lãi thấp <10%, mã kéo lãi xuống) cho 3 shop Shopee, rồi đề xuất giá / combo / đơn tối thiểu cho chủ shop duyệt. Dùng khi chủ shop hỏi "đơn nào lỗ", "mã nào lãi thấp/lãi tốt", "lãi tuần này", "có nên tăng giá/làm combo".
---

# Lãi/lỗ theo đơn & theo mã

## Định nghĩa (nói đúng với chủ shop)
- Lãi đơn = doanh thu (phần bán được sau hoàn) − giá vốn (giá nhập gần nhất) − phí sàn (theo từng đơn).
- Theo NGÀY GIAO THÀNH CÔNG. **TRƯỚC quảng cáo**, chưa trừ chi phí hoàn (`chi_hoan` để riêng) và chi phí cố định → luôn ghi câu này khi báo số.
- `thieu_gv=1`: đơn có mã thiếu giá vốn → lãi TẠM, cao hơn thực. `hoan_ca=1`: hoàn cả đơn (lãi 0) → bỏ khỏi phân tích lãi thấp.
- Lãi theo mã (`ban_hang_theo_ma`, `the_san_pham.lai_sau_phi_san`) ĐÃ trừ phí sàn phân bổ theo dòng.

## Bước làm
1. `tinh_trang_du_lieu` → ghi giờ dữ liệu. `quyet_dinh_chu_shop` (ke_toan, san_pham, marketing) → không đề xuất ngược quyết định cũ.
2. `lai_lo_theo_don` kieu=tom_tat, so_ngay=7 (tối đa 14) → mỗi shop: số đơn, lãi, đơn lỗ, tiền lỗ, đơn lãi thấp, đơn thiếu giá vốn.
   Dự phòng HTTP: `GET https://ndg-sync.ndg-ai.workers.dev/nao/lai-lo?so_ngay=7&kieu=tom_tat`.
3. Mặc định 7 ngày (chủ shop 04/12: "7 ngày là đủ"). Lấy hết trang bằng HTTP (gọn hơn MCP): vòng `curl /nao/lai-lo?so_ngay=7&kieu=danh_sach&shop=<s>&tu=<tiep>` lưu từng trang ra scratchpad đến khi `tiep` null. Hoặc `lai_lo_theo_don` kieu=danh_sach theo TỪNG shop (300 đơn/lần, xếp lãi thấp nhất trước). Kết quả lớn → client lưu file; nếu `tiep` khác null thì gọi tiếp `tu=<tiep>` đến hết (đơn lãi% thấp nhưng tiền lãi lớn nằm ở trang sau).
4. Gộp theo mã: `python3 .claude/skills/lai-lo-don/gop_theo_ma.py <file1> [file2…] [--nguong 0.10]` → mã nào xuất hiện nhiều trong đơn lỗ/lãi thấp, DT TB/đơn, bao nhiêu đơn CHỈ có 1 mã đó (đơn nhỏ lẻ).
5. Với 5–10 mã đứng đầu: `the_san_pham ma=<mã>` → giá bán Nhanh, giá nhập gần nhất + NCC, tồn, bán 30 ngày từng shop; `ban_hang_theo_ma sku=<mã>` → `ty_le_phi_san_theo_don_phan_tram`.
6. Chẩn đoán từng mã (chọn 1):
   - Đơn nhỏ (DT/đơn < ~30k): phí sàn cố định/đơn ăn hết lãi → đề xuất đơn tối thiểu, bán theo bộ/lốc, combo kèm mã lãi tốt.
   - Giá bán thấp so với giá nhập (biên < ~35% trước phí sàn ~30%): đề xuất giá mới = giá nhập ÷ (1 − 0,31 − biên mục tiêu).
   - Thiếu giá vốn: ghi "Yêu cầu cho Hệ thống / kế toán: bổ sung phiếu nhập".
6b. LUÔN kèm TOP MÃ DOANH SỐ (chủ shop yêu cầu 04/12): `ban_hang_theo_ma` cùng kỳ, từng shop, so_dong 10–15 (doanh thu · lãi · % lãi) + `xep_theo=lai` toàn HKD; phân 3 nhóm: chủ lực lãi tốt ≥25% / kéo doanh số 17–24% / doanh số lớn lãi mỏng ≤15%.
7. Kết quả: bảng ngắn (mã, shop, số đơn xấu, DT TB/đơn, giá bán, giá nhập, phí sàn %, đề xuất). Trả lời trong CHAT; chỉ tạo tài liệu Lark khi chủ shop yêu cầu. Nếu được yêu cầu → tài liệu Lark (`python3 .claude/skills/lai-lo-don/day_len_lark.py <doc_id> <file.md>` sau khi tạo doc) (chuyển chủ sở hữu `member_id:"CHU_SHOP"`), nháp ở `output/`.

6c. Nếu hỏi 'giảm giá vốn bao nhiêu': `ban_hang_theo_ma` toàn HKD so_dong 40 → điền vào `giam_gia_von.py` → GV/đv hiện tại, GV/đv mục tiêu cho lãi 20% và 25%, % cần giảm, tiền tiết kiệm/30 ngày. Song song `gia_ban_muc_tieu.py`: giá bán TB/đv mục tiêu = GV/đv ÷ (1 − phí sàn% − mục tiêu) và % tăng giá (cho mã không giảm được giá vốn). Giá ở đây là giá THỰC THU trung bình (sau voucher), không phải giá niêm yết. Gom mã cùng NCC/cùng giá nhập (VD túi rác EIG 4 size) để đàm phán 1 lần.

## Kiểm tra kết quả
- Σ lãi các shop ở tom_tat ≈ `lai_lo_theo_ngay` cùng kỳ (Điều phối đã kiểm lệch vài chục đồng).
- Ghi rõ đã đọc bao nhiêu đơn / tổng bao nhiêu (nếu chưa đọc hết các trang).
- Không nêu tên/SĐT khách; mã đơn chỉ dùng khi cần tra.

## Ranh giới
- Đề xuất giá / combo / QC = việc Marketing + chủ shop duyệt → ghi mục "Việc chuyển sang" (Marketing), KHÔNG tự sửa giá trên Nhanh/Shopee.
- Mặt tiền cho người: Base Lark "HKD – Lãi lỗ" (LdlrbFrKgaMPt4sxSsKjZgTFpSc; bảng Theo ngày / Sản phẩm 30 ngày / Đơn hàng; tối đa 2.000 dòng/bảng). KHÔNG sửa cột hệ thống. Chủ shop gõ /lailo trong chat bot để xem thẻ biểu đồ — không tự gửi.
- Cần thêm cột/số → send_message Điều phối (cần gì, để làm gì, ví dụ).

## Lịch sử chạy
- 04/12/2026 chạy thử MBMT 7 ngày (300/909 đơn đầu): 70 đơn lỗ/lãi <10%; đứng đầu PC-CD50-KN (ca đong 50ml) 25 đơn, DT TB 9.500đ, toàn đơn 1 mã → nhóm "đơn nhỏ"; HGK-NM-6/NM-4 (hộp giấy cupcake) 18 đơn ~7–9k; màu siro MS-*210 nhiều đơn lãi thấp ở giá 55–82k → cần xem giá nhập.
- 04/12/2026 chạy thật 7 ngày cả 3 shop (đọc hết 3.369 đơn) + top mã: Lark docx Hojzdj0p4oWJYExf6jMjnQnLpjf. Phát hiện: màu siro MS-*210 giá thấp (nhập 34,6k bán 55–60k), ống hút bọc màng SPP ~12%, túi rác EIG 13%, máy đánh bọt DC-2018W 10%; MNR26x24 là mã lãi nhiều nhất HKD.
