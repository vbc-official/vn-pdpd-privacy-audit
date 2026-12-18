---
name: vn-pdpd-privacy-audit
description: Kiểm toán website, ứng dụng, chính sách bảo mật HTML và cấu hình JSON theo quy định Bảo vệ dữ liệu cá nhân Việt Nam (Nghị định 13/2023/NĐ-CP & Luật Bảo vệ dữ liệu cá nhân 2025/2026), quét banner cookie/consent và tạo hồ sơ DPIA chuẩn Nghị định 30/2020/NĐ-CP.
---

# Kiểm toán Bảo vệ Dữ liệu Cá nhân Việt Nam (`vn-pdpd-privacy-audit`)

Sử dụng skill này khi người dùng cần kiểm toán website, ứng dụng, chính sách bảo mật HTML hoặc file cấu hình theo **Nghị định 13/2023/NĐ-CP** và **Luật Bảo vệ dữ liệu cá nhân 2025/2026**, hoặc tạo các biểu mẫu pháp lý tiếng Việt chuẩn **Nghị định 30/2020/NĐ-CP** (Chính sách bảo mật, Hồ sơ DPIA, Đánh giá tác động chuyển dữ liệu ra nước ngoài, Phiếu đồng ý).

## Tính năng

1. **Kiểm toán 11 nội dung công khai bắt buộc (Điều 13, Nghị định 13/2023/NĐ-CP)**:
   - Mục đích xử lý, loại dữ liệu (cơ bản và nhạy cảm), cách thức xử lý, bên thứ ba liên quan, rủi ro và hậu quả không mong muốn, thời gian lưu trữ, quyền của chủ thể dữ liệu, quy trình xóa/hạn chế xử lý (SLA 72 giờ), danh tính bên kiểm soát dữ liệu, liên hệ bộ phận DPO và thông báo chuyển dữ liệu ra nước ngoài.
2. **Quét tuân thủ Consent và Cookie (Điều 11)**:
   - Phát hiện ô checkbox tích sẵn, thiếu banner cookie, nút từ chối không ngang hàng với nút đồng ý, thiếu liên kết rút lại sự đồng ý và các trình theo dõi bên thứ ba chưa được kiểm soát (GTM/GA, Meta Pixel, TikTok, Hotjar, Mixpanel, Segment).
3. **Chuẩn bị hồ sơ DPIA và Chuyển dữ liệu ra nước ngoài (Điều 24 và Điều 25)**:
   - Tạo checklist có cấu trúc cho Hồ sơ đánh giá tác động xử lý dữ liệu cá nhân (DPIA) và Hồ sơ đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài để nộp Cục A05 (Bộ Công an) trong vòng 60 ngày.
4. **Biểu mẫu pháp lý chuẩn Nghị định 30/2020/NĐ-CP**:
   - Chính sách bảo mật tiếng Việt khổ A4 sẵn sàng in (`templates/privacy-policy-nd30.html`) và tạo Phiếu đồng ý (`--generate-consent`).

## Quy trình thực hiện

1. **Kiểm toán cấu hình ứng dụng hoặc chính sách HTML**:
   ```bash
   python scripts/pdpd_audit.py templates/sample-app-config.json --format md
   python scripts/pdpd_audit.py templates/privacy-policy-nd30.html --format json
   ```
2. **Quét Consent và trình theo dõi**:
   ```bash
   node scripts/consent_scanner.js templates/privacy-policy-nd30.html --json
   ```
3. **Tạo checklist DPIA và Chuyển dữ liệu ra nước ngoài**:
   ```bash
   node scripts/dpia_generator.ts --input templates/sample-app-config.json --format md
   ```
4. **Tra cứu tài liệu pháp lý**:
   - Đọc `references/pdpd-checklist-nd13-2023.md` để xem yêu cầu Điều 11/13/16/17 và thời hạn 72 giờ / 60 ngày.
   - Đọc `references/dpia-cross-border-guide.md` để xem cấu trúc hồ sơ nộp A05 theo Điều 24/25 và quy chuẩn thể thức Nghị định 30/2020.
