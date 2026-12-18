---
name: vn-pdpd-privacy-audit
description: Kiểm toán website, ứng dụng, chính sách bảo mật HTML và cấu hình JSON theo Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 và Nghị định số 356/2025/NĐ-CP (thay thế NĐ 13/2023/NĐ-CP), xét miễn trừ Điều 41, quét cookie/consent và tạo hồ sơ DPIA chuẩn Nghị định 30/2020/NĐ-CP.
---

# Kiểm toán Bảo vệ Dữ liệu Cá nhân Việt Nam (`vn-pdpd-privacy-audit`)

Sử dụng skill này khi người dùng cần kiểm toán website, ứng dụng, chính sách bảo mật HTML hoặc file cấu hình JSON theo **Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15** (hiệu lực 01/01/2026) và **Nghị định số 356/2025/NĐ-CP** (hiệu lực 01/01/2026, thay thế Nghị định 13/2023/NĐ-CP), hoặc tạo các biểu mẫu pháp lý tiếng Việt chuẩn **Nghị định 30/2020/NĐ-CP**.

## Tính năng

1. **Kiểm toán tuân thủ công khai, phân loại dữ liệu và SLA kép (Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP)**:
   - Kiểm tra 11 nội dung công khai bắt buộc và quy trình xử lý yêu cầu xóa/hạn chế/rút lại sự đồng ý theo SLA kép: phản hồi ban đầu **<= 02 ngày làm việc**, hoàn tất xóa toàn bộ dữ liệu (bao gồm bên xử lý và bên thứ ba) **<= 20 ngày**, nghiêm cấm khôi phục dữ liệu đã xóa.
   - Kiểm tra phân loại dữ liệu mới: cảnh báo nếu còn CMND 9 số cũ trong dữ liệu cơ bản hoặc phân loại nhầm dữ liệu theo dõi hành vi, lịch sử đăng nhập/giao dịch ngân hàng, chứng khoán, bảo hiểm vào dữ liệu cơ bản.
   - Đánh giá điều kiện miễn trừ 5 năm cho SME, Startup, Doanh nghiệp siêu nhỏ và Hộ kinh doanh theo **Điều 41 Nghị định 356/2025/NĐ-CP**.
2. **Quét tuân thủ Consent, Cookie và Cảnh báo Luật lỗi thời (`OUTDATED_LAW`)**:
   - Phát hiện ô checkbox tích sẵn, thiếu banner cookie, nút từ chối không ngang hàng với nút đồng ý, thiếu liên kết rút lại sự đồng ý.
   - Gắn cờ các trình theo dõi hành vi (`Meta Pixel`, `TikTok Pixel`, `Hotjar`, `Mixpanel`, `GA4`) là **Dữ liệu cá nhân nhạy cảm** theo Nghị định 356/2025/NĐ-CP và cảnh báo `OUTDATED_LAW` nếu HTML vẫn viện dẫn Nghị định 13/2023/NĐ-CP.
3. **Chuẩn bị hồ sơ DPIA và Chuyển dữ liệu ra nước ngoài (Cục A05)**:
   - Tạo checklist Hồ sơ DPIA và Chuyển dữ liệu ra nước ngoài nộp **01 bản gốc** cho Cục A05 (Bộ Công an) trong vòng **60 ngày** (A05 phản hồi trong **11 ngày làm việc**, cập nhật định kỳ **6 tháng** hoặc **10 ngày** với thay đổi lớn), kèm cảnh báo mức phạt tối đa **5% doanh thu năm trước tại Việt Nam** hoặc **3 tỷ đồng**.
4. **Biểu mẫu pháp lý chuẩn Nghị định 30/2020/NĐ-CP**:
   - Chính sách bảo mật tiếng Việt khổ A4 sẵn sàng in (`templates/privacy-policy-nd30.html`) và tạo Phiếu đồng ý (`--generate-consent`).

## Quy trình thực hiện

1. **Kiểm toán cấu hình ứng dụng hoặc chính sách HTML**:
   ```bash
   python scripts/pdpd_audit.py templates/sample-app-config.json --format md
   python scripts/pdpd_audit.py templates/privacy-policy-nd30.html --format json
   ```
2. **Quét Consent và trình theo dõi hành vi**:
   ```bash
   node scripts/consent_scanner.js templates/privacy-policy-nd30.html --json
   ```
3. **Tạo checklist DPIA và Chuyển dữ liệu ra nước ngoài**:
   ```bash
   node scripts/dpia_generator.ts --input templates/sample-app-config.json --format md
   ```
4. **Tra cứu tài liệu pháp lý**:
   - Đọc `references/pdpd-checklist-luat91-nd356.md` để xem quy định phân loại dữ liệu, SLA kép 02 ngày làm việc / 20 ngày, miễn trừ Điều 41 và mức phạt 5% / 3 tỷ đồng.
   - Đọc `references/dpia-cross-border-guide.md` để xem cấu trúc hồ sơ nộp Cục A05 (60 ngày, phản hồi 11 ngày làm việc, cập nhật 6 tháng / 10 ngày) và quy chuẩn thể thức Nghị định 30/2020/NĐ-CP.
