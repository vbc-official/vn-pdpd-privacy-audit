# Hướng dẫn Lập Hồ sơ DPIA và Chuyển Dữ liệu ra Nước ngoài (Luật 91/2025/QH15 & Nghị định 356/2025/NĐ-CP)

Tài liệu này hướng dẫn cấu trúc bắt buộc, điều kiện miễn trừ và quy trình nộp hồ sơ cho Cục An ninh mạng và phòng, chống tội phạm sử dụng công nghệ cao (**Cục A05 - Bộ Công an**) theo **Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15** (hiệu lực 01/01/2026) và **Nghị định số 356/2025/NĐ-CP** (hiệu lực 01/01/2026, thay thế Nghị định 13/2023/NĐ-CP):

1. **Hồ sơ Đánh giá tác động xử lý dữ liệu cá nhân (DPIA)**.
2. **Hồ sơ Đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài**.

## 1. Đối tượng Lập hồ sơ và Điều kiện Miễn trừ (Điều 41 NĐ 356/2025/NĐ-CP)

Mọi Bên kiểm soát dữ liệu, Bên kiểm soát và xử lý dữ liệu, Bên xử lý dữ liệu phải lập và lưu giữ hồ sơ DPIA từ thời điểm bắt đầu xử lý, đồng thời nộp **01 bản gốc** cho **Cục A05 (Bộ Công an)** trong thời hạn **60 ngày**.

**Quy tắc miễn trừ 5 năm (Điều 41 Nghị định 356/2025/NĐ-CP):**
Doanh nghiệp nhỏ và vừa (SME), doanh nghiệp khởi nghiệp sáng tạo (Startup), doanh nghiệp siêu nhỏ và hộ kinh doanh (HKD) được miễn trừ nghĩa vụ lập/nộp DPIA và chỉ định nhân sự DPO trong 5 năm đầu, **TRỪ KHI** phát sinh một trong 3 điều kiện:
- Kinh doanh dịch vụ xử lý dữ liệu cá nhân; HOẶC
- Xử lý dữ liệu cá nhân nhạy cảm (bao gồm theo dõi hành vi trên không gian mạng, lịch sử đăng nhập/giao dịch ngân hàng, chứng khoán, bảo hiểm, thông tin vi phạm pháp luật); HOẶC
- Xử lý dữ liệu của từ **100.000 chủ thể dữ liệu trở lên**.

## 2. Nội dung Bắt buộc của Hồ sơ DPIA

1. **Thông tin Tổ chức và DPO**: Tên pháp nhân, địa chỉ trụ sở, mã số doanh nghiệp, website, thông tin liên hệ nhân sự/bộ phận DPO.
2. **Mục đích và Cơ sở Pháp lý**: Chi tiết mục đích xử lý và căn cứ pháp lý (sự đồng ý rõ ràng hoặc trường hợp luật định).
3. **Phân loại Dữ liệu và Quy mô**:
   - Dữ liệu cơ bản (đã loại bỏ CMND 9 số cũ, MST riêng lẻ, BHXH riêng lẻ).
   - Dữ liệu nhạy cảm (bao gồm theo dõi hành vi trực tuyến, lịch sử giao dịch/đăng nhập ngân hàng, chứng khoán, bảo hiểm, mọi hành vi vi phạm pháp luật).
   - Số lượng chủ thể dữ liệu dự kiến và việc xử lý dữ liệu trẻ em (nếu có).
4. **Cách thức Xử lý và Bên thứ ba**: Luồng dữ liệu, bên xử lý, bên thứ ba và thời gian lưu trữ.
5. **Đánh giá Rủi ro và Biện pháp Bảo vệ**:
   - Biện pháp kỹ thuật: Mã hóa TLS 1.3 khi truyền tải, AES-256 khi lưu trữ, kiểm soát truy cập theo vai trò (RBAC), MFA, nhật ký kiểm toán.
   - Biện pháp tổ chức: Chỉ định DPO, cam kết bảo mật (NDA), quy trình ứng phó sự cố (thông báo Cục A05 trong 72 giờ).
6. **Quy trình Thực hiện Quyền Chủ thể Dữ liệu (SLA kép)**:
   - Phản hồi ban đầu trong vòng **<= 02 ngày làm việc**.
   - Hoàn tất xóa toàn bộ dữ liệu (bao gồm tại bên xử lý và bên thứ ba) trong vòng **<= 20 ngày**.
   - Nghiêm cấm khôi phục dữ liệu đã xóa.

## 3. Hồ sơ Đánh giá Tác động Chuyển Dữ liệu ra Nước ngoài

Bắt buộc lập và nộp **01 bản gốc** cho **Cục A05** trong vòng **60 ngày** kể từ ngày chuyển dữ liệu khi dữ liệu cá nhân của công dân Việt Nam được:
- Lưu trữ trên máy chủ đặt ngoài lãnh thổ Việt Nam (AWS Singapore/US, GCP, Azure, hệ thống SaaS nước ngoài);
- Chuyển giao cho công ty mẹ, chi nhánh, đối tác hoặc nhà cung cấp phân tích/quảng cáo ở nước ngoài;
- Truy cập từ xa bởi nhân sự hoặc kỹ sư vận hành ở ngoài lãnh thổ Việt Nam.

Nội dung hồ sơ gồm: thông tin bên chuyển và bên nhận ở nước ngoài, mục đích và loại dữ liệu chuyển giao, quốc gia/vùng cloud lưu trữ, thỏa thuận xử lý dữ liệu (DPA/SCC) ràng buộc, bằng chứng sự đồng ý của chủ thể dữ liệu và cơ chế tạm dừng chuyển dữ liệu theo yêu cầu của Cục A05.

## 4. Thời hạn Nộp, Phản hồi, Cập nhật và Mức Phạt

- **Nộp hồ sơ ban đầu**: **01 bản gốc** nộp Cục A05 trong vòng **60 ngày** kể từ ngày bắt đầu xử lý / chuyển dữ liệu.
- **Thời hạn phản hồi của Cục A05**: **11 ngày làm việc** kể từ ngày tiếp nhận hồ sơ hợp lệ.
- **Cập nhật hồ sơ**: Cập nhật định kỳ mỗi **6 tháng** nếu có thay đổi, hoặc thông báo trong vòng **10 ngày** khi có thay đổi lớn (thay đổi mục đích, loại dữ liệu nhạy cảm, bên nhận ở nước ngoài).
- **Chế tài xử phạt tối đa**: Lên đến **5% doanh thu năm trước liền kề tại Việt Nam** hoặc **3 tỷ đồng** (3.000.000.000 VNĐ) đối với các hành vi vi phạm nghiêm trọng.

## 5. Quy chuẩn Thể thức Văn bản theo Nghị định 30/2020/NĐ-CP

Khi in hoặc xuất tài liệu pháp lý tiếng Việt (Chính sách bảo mật, DPIA, Phiếu đồng ý):
- **Khổ giấy**: A4 (210mm x 297mm).
- **Lề trang**: Trên 20-25mm, Dưới 20-25mm, Trái 30-35mm, Phải 15-20mm.
- **Phông chữ**: Times New Roman, cỡ chữ 13-14pt, giãn dòng 1.3-1.5.
- **Quốc hiệu và Tiêu ngữ**: Tên cơ quan/tổ chức (trái) và `CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM / Độc lập - Tự do - Hạnh phúc` (phải).
- **Chữ ký**: Khối ký tên (`ĐẠI DIỆN TỔ CHỨC` / `NGƯỜI LẬP HỒ SƠ`) kèm địa danh, ngày tháng năm.
