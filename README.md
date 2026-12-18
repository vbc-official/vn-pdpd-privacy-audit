# vn-pdpd-privacy-audit

Bộ công cụ kiểm toán tuân thủ và tạo biểu mẫu pháp lý không phụ thuộc thư viện ngoài cho **Bảo vệ dữ liệu cá nhân Việt Nam** (**Nghị định 13/2023/NĐ-CP** và **Luật Bảo vệ dữ liệu cá nhân 2025/2026**).

## Tính năng chính

- **Kiểm toán 11 nội dung công khai bắt buộc (Điều 13)**: Kiểm tra cấu hình JSON và chính sách bảo mật HTML đầy đủ 11 nội dung bắt buộc (mục đích xử lý, loại dữ liệu cơ bản/nhạy cảm, cách thức xử lý, bên thứ ba liên quan, rủi ro và hậu quả, thời gian lưu trữ, quyền của chủ thể dữ liệu, quy trình xóa/hạn chế xử lý theo SLA 72 giờ, thông tin bên kiểm soát dữ liệu, liên hệ DPO, thông báo chuyển dữ liệu ra nước ngoài).
- **Quét đồng ý (Consent) và Cookie (Điều 11)**: Quét mã HTML/JS để phát hiện ô tích chọn sẵn (pre-ticked checkbox), thiếu banner thông báo cookie, thiếu nút từ chối ngang hàng, thiếu liên kết rút lại sự đồng ý và các mã theo dõi bên thứ ba (GTM/GA, Meta Pixel, TikTok, Hotjar, Mixpanel, Segment).
- **Tạo hồ sơ DPIA và Chuyển dữ liệu ra nước ngoài (Điều 24 và Điều 25)**: Xuất checklist Hồ sơ đánh giá tác động xử lý dữ liệu cá nhân (DPIA) và Đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài phục vụ nộp Cục A05 (Bộ Công an) trong thời hạn 60 ngày.
- **Biểu mẫu chuẩn Nghị định 30/2020/NĐ-CP**: Chính sách bảo mật tiếng Việt khổ A4 sẵn sàng in (`templates/privacy-policy-nd30.html`) và công cụ tạo Phiếu đồng ý (Consent Form).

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

# Quét HTML/JS tìm banner cookie & trình theo dõi bên thứ ba (Node 26)
node scripts/consent_scanner.js templates/privacy-policy-nd30.html --json

# Script chạy tổng hợp trên POSIX Bash / Windows PowerShell
./scripts/run_pdpd_audit.sh audit templates/sample-app-config.json --format json
.\scripts\Invoke-PdpdAudit.ps1 -Mode Audit -Target .\templates\sample-app-config.json -Format md
```

## Giấy phép

Giấy phép MIT - Bản quyền (c) 2026 Cộng đồng Doanh nghiệp Việt Nam (VBC).

## Hệ sinh thái AI Skill VBC
- Khám phá và cài đặt nhanh toàn bộ **1.166+ AI Skill** của VBC tại: [vbc-skill-cli](https://github.com/vbc-official/vbc-skill-cli)
