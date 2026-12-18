# vn-pdpd-privacy-audit

Bộ công cụ kiểm toán tuân thủ và tạo biểu mẫu pháp lý không phụ thuộc thư viện ngoài cho **Bảo vệ dữ liệu cá nhân Việt Nam** theo **Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15** (hiệu lực từ 01/01/2026) và **Nghị định số 356/2025/NĐ-CP** (ban hành 31/12/2025, hiệu lực từ 01/01/2026, thay thế Nghị định 13/2023/NĐ-CP).

## Tính năng chính

- **Kiểm toán 11 nội dung công khai bắt buộc (Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP)**: Kiểm tra cấu hình JSON và chính sách bảo mật HTML đầy đủ 11 nội dung bắt buộc, phân loại dữ liệu mới (loại bỏ CMND 9 số/MST/BHXH riêng lẻ khỏi dữ liệu cơ bản; mở rộng dữ liệu nhạy cảm gồm theo dõi hành vi trên không gian mạng, lịch sử đăng nhập/giao dịch ngân hàng, chứng khoán, bảo hiểm, toàn bộ hành vi vi phạm pháp luật) và SLA kép (**<= 02 ngày làm việc** phản hồi ban đầu, **<= 20 ngày** hoàn tất xóa toàn bộ dữ liệu, nghiêm cấm khôi phục dữ liệu đã xóa).
- **Đánh giá miễn trừ 5 năm cho SME, Startup, Siêu nhỏ, Hộ kinh doanh (Điều 41 NĐ 356/2025/NĐ-CP)**: Tự động xét điều kiện miễn trừ lập DPIA/chỉ định DPO trừ khi kinh doanh dịch vụ xử lý dữ liệu, xử lý dữ liệu nhạy cảm hoặc từ 100.000 chủ thể dữ liệu trở lên.
- **Quét đồng ý (Consent), Cookie và Luật lỗi thời (`OUTDATED_LAW`)**: Quét mã HTML/JS để phát hiện ô tích chọn sẵn, thiếu banner cookie, thiếu nút từ chối ngang hàng, thiếu liên kết rút lại sự đồng ý, gắn cờ trình theo dõi hành vi (`Meta Pixel`, `TikTok Pixel`, `Hotjar`, `Mixpanel`, `GA4`) là dữ liệu nhạy cảm và cảnh báo `OUTDATED_LAW` nếu tài liệu vẫn viện dẫn Nghị định 13/2023/NĐ-CP còn hiệu lực.
- **Tạo hồ sơ DPIA và Chuyển dữ liệu ra nước ngoài**: Xuất checklist Hồ sơ DPIA và Chuyển dữ liệu ra nước ngoài chuẩn nộp **01 bản gốc** cho **Cục A05 (Bộ Công an)** trong **60 ngày** (A05 phản hồi trong **11 ngày làm việc**, cập nhật định kỳ **6 tháng** hoặc **10 ngày** khi có thay đổi lớn; cảnh báo mức phạt tối đa **5% doanh thu năm trước tại Việt Nam** hoặc **3 tỷ đồng**).
- **Biểu mẫu chuẩn Nghị định 30/2020/NĐ-CP**: Chính sách bảo mật tiếng Việt khổ A4 sẵn sàng in (`templates/privacy-policy-nd30.html`) và công cụ tạo Phiếu đồng ý.

## Đầu vào và Đầu ra

- **Đầu vào**: File JSON cấu hình quyền riêng tư ứng dụng (`templates/sample-app-config.json`), trang web hoặc chính sách bảo mật HTML (`templates/privacy-policy-nd30.html`), hoặc thư mục mã nguồn.
- **Đầu ra**: Báo cáo kiểm toán tuân thủ (`json` hoặc `md`), checklist DPIA (`md` hoặc `json`), tóm tắt kết quả quét consent/cookie và các biểu mẫu pháp lý tiếng Việt.

## Cài đặt

Không cần cài đặt thư viện ngoài (`pip` hoặc `npm` dependencies = 0). Chỉ cần Python 3.12+ và/hoặc Node.js 26+.

```bash
git clone https://github.com/vbc-official/vn-pdpd-privacy-audit.git
cd vn-pdpd-privacy-audit
```

## Các lệnh CLI chính

```bash
# Kiểm toán cấu hình JSON hoặc chính sách bảo mật HTML (Python 3.12 stdlib)
python scripts/pdpd_audit.py templates/sample-app-config.json --format md
python scripts/pdpd_audit.py templates/privacy-policy-nd30.html --format json

# Tạo checklist DPIA & Chuyển dữ liệu ra nước ngoài (Node 26 native TypeScript)
node scripts/dpia_generator.ts --input templates/sample-app-config.json --format md

# Quét HTML/JS tìm banner cookie & trình theo dõi hành vi (Node 26)
node scripts/consent_scanner.js templates/privacy-policy-nd30.html --json

# Script chạy tổng hợp trên POSIX Bash / Windows PowerShell
./scripts/run_pdpd_audit.sh audit templates/sample-app-config.json --format json
.\scripts\Invoke-PdpdAudit.ps1 -Mode Audit -Target .\templates\sample-app-config.json -Format md
```

## Giấy phép

Giấy phép MIT - Bản quyền (c) 2026 Cộng đồng Doanh nghiệp Việt Nam (VBC).

## Hệ sinh thái AI Skill VBC
- Khám phá và cài đặt nhanh toàn bộ **1.166+ AI Skill** của VBC tại: [vbc-skill-cli](https://github.com/vbc-official/vbc-skill-cli)
