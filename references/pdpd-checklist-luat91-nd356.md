# Danh mục Kiểm toán Tuân thủ Bảo vệ Dữ liệu Cá nhân Việt Nam (Luật 91/2025/QH15 & Nghị định 356/2025/NĐ-CP)

Tài liệu này tổng hợp các yêu cầu bắt buộc về bảo vệ dữ liệu cá nhân theo **Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15** (hiệu lực từ ngày 01/01/2026) và **Nghị định số 356/2025/NĐ-CP** (ban hành ngày 31/12/2025, hiệu lực từ ngày 01/01/2026, thay thế Nghị định 13/2023/NĐ-CP) áp dụng cho website, ứng dụng di động và hệ thống doanh nghiệp tại Việt Nam.

## 1. Phân loại Dữ liệu Cá nhân (Luật 91/2025/QH15 & Nghị định 356/2025/NĐ-CP)

- **Dữ liệu cá nhân cơ bản**: Họ và tên, ngày tháng năm sinh, giới tính, quốc tịch, nơi sinh, nơi thường trú/tạm trú/liên hệ, số điện thoại, email, số định danh cá nhân (CCCD/Hộ chiếu), biển số xe, tình trạng hôn nhân, thông tin tài khoản số. Lưu ý: Đã loại bỏ CMND 9 số cũ, mã số thuế (MST) riêng lẻ và số bảo hiểm xã hội (BHXH) riêng lẻ khỏi danh mục mặc định.
- **Dữ liệu cá nhân nhạy cảm (mở rộng)**: Quan điểm chính trị/tôn giáo, tình trạng sức khỏe, dữ liệu sinh trắc học, dữ liệu di truyền, nguồn gốc chủng tộc/dân tộc, đời sống/xu hướng tình dục, toàn bộ thông tin về hành vi vi phạm pháp luật (không giới hạn ở án tích), dữ liệu vị trí chính xác, thông tin tài chính/tín dụng, **lịch sử đăng nhập và lịch sử giao dịch ngân hàng, chứng khoán, bảo hiểm**, và **dữ liệu theo dõi hành vi trên không gian mạng** (behavioral tracking, cookie định danh/quảng cáo như Meta Pixel, TikTok Pixel, Hotjar, Mixpanel, GA4).

## 2. Yêu cầu về Sự đồng ý (Consent) và Cookie (Luật 91/2025/QH15)

1. **Rõ ràng và chủ động**: Sự im lặng hoặc ô checkbox tích chọn sẵn (pre-ticked) KHÔNG được coi là sự đồng ý hợp pháp.
2. **Chi tiết theo từng mục đích (Granular)**: Phải tách biệt sự đồng ý cho từng mục đích xử lý (dịch vụ cốt lõi, phân tích hành vi, tiếp thị quảng cáo, chia sẻ bên thứ ba).
3. **Kiểm chứng được**: Thể hiện ở định dạng có thể in, sao chép bằng văn bản hoặc thông điệp dữ liệu điện tử (tích chọn, SMS, email, giọng nói).
4. **Dễ dàng rút lại sự đồng ý**: Chủ thể dữ liệu phải có cơ chế rút lại sự đồng ý thuận tiện, không gây cản trở.
5. **Thông báo riêng cho dữ liệu nhạy cảm**: Khi thu thập dữ liệu nhạy cảm (bao gồm theo dõi hành vi qua cookie/pixel), phải thông báo rõ ràng đây là dữ liệu cá nhân nhạy cảm.
6. **Chặn script theo dõi trước khi đồng ý**: Các trình theo dõi hành vi (GA4, Meta Pixel, TikTok Pixel, Hotjar, Mixpanel) không được kích hoạt trước khi người dùng đồng ý. Nút từ chối phải ngang hàng với nút đồng ý.

## 3. Nội dung Công khai Bắt buộc trong Chính sách Bảo mật

Trước khi xử lý dữ liệu cá nhân, Bên kiểm soát / Bên xử lý dữ liệu phải thông báo đầy đủ cho chủ thể dữ liệu:

1. **Mục đích xử lý**: Nêu rõ mục đích cụ thể cho từng nhóm dữ liệu.
2. **Loại dữ liệu cá nhân**: Liệt kê chính xác dữ liệu cơ bản và dữ liệu nhạy cảm (theo phân loại mới của NĐ 356/2025/NĐ-CP).
3. **Cách thức xử lý**: Thu thập, ghi nhận, phân tích, mã hóa, lưu trữ, chia sẻ, xóa dữ liệu.
4. **Bên thứ ba có liên quan**: Tổ chức/cá nhân tiếp nhận hoặc đồng xử lý dữ liệu (hạ tầng cloud, thanh toán, phân tích, SDK).
5. **Hậu quả, thiệt hại không mong muốn**: Rủi ro rò rỉ dữ liệu và biện pháp phòng ngừa, ứng phó.
6. **Thời gian bắt đầu và kết thúc xử lý**: Thời hạn lưu trữ và điều kiện xóa dữ liệu.
7. **Quyền của chủ thể dữ liệu**: Quyền được biết, đồng ý, truy cập, chỉnh sửa, rút lại sự đồng ý, yêu cầu xóa, hạn chế xử lý, phản đối, khiếu nại và yêu cầu bồi thường.
8. **Cách thức xóa, hủy, hạn chế xử lý và SLA kép**: Phản hồi ban đầu trong vòng **02 ngày làm việc** và hoàn tất xóa toàn bộ dữ liệu (bao gồm bên xử lý và bên thứ ba) trong vòng **20 ngày**; cam kết **nghiêm cấm khôi phục dữ liệu đã xóa**.
9. **Thông tin Bên kiểm soát / Xử lý dữ liệu**: Tên pháp nhân, mã số doanh nghiệp, địa chỉ trụ sở.
10. **Thông tin Bộ phận / Nhân sự Bảo vệ dữ liệu cá nhân (DPO)**: Email, số điện thoại và đầu mối liên hệ chuyên trách.
11. **Thông báo chuyển dữ liệu ra nước ngoài**: Nêu rõ quốc gia đích, mục đích và các biện pháp bảo vệ ràng buộc.

## 4. Miễn trừ 5 năm cho SME, Startup, Doanh nghiệp Siêu nhỏ và Hộ kinh doanh (Điều 41 NĐ 356/2025/NĐ-CP)

Theo **Điều 41 Nghị định 356/2025/NĐ-CP**, doanh nghiệp nhỏ và vừa (SME), doanh nghiệp khởi nghiệp sáng tạo (Startup), doanh nghiệp siêu nhỏ và hộ kinh doanh (HKD) được **miễn trừ 5 năm** nghĩa vụ lập, nộp hồ sơ DPIA và chỉ định bộ phận/nhân sự bảo vệ dữ liệu chuyên trách, **TRỪ KHI** thuộc một trong các trường hợp ngoại lệ sau:

- Kinh doanh dịch vụ xử lý dữ liệu cá nhân (`is_data_processing_service = true`); HOẶC
- Có xử lý dữ liệu cá nhân nhạy cảm (`processes_sensitive_data = true`); HOẶC
- Xử lý dữ liệu cá nhân của từ **100.000 chủ thể dữ liệu trở lên** (`estimated_subjects >= 100000`).

## 5. Thời hạn Pháp lý và Chế tài Xử phạt

- **<= 02 ngày làm việc**: Thời hạn phản hồi ban đầu đối với yêu cầu xóa, hạn chế xử lý hoặc rút lại sự đồng ý của chủ thể dữ liệu.
- **<= 20 ngày**: Thời hạn hoàn tất xóa toàn bộ dữ liệu (kể cả tại bên xử lý và bên thứ ba); nghiêm cấm khôi phục dữ liệu đã xóa.
- **72 giờ**: Thời hạn thông báo cho Cục An ninh mạng và phòng, chống tội phạm sử dụng công nghệ cao (**Cục A05 - Bộ Công an**) khi phát hiện sự cố vi phạm dữ liệu cá nhân.
- **60 ngày**: Thời hạn nộp **01 bản gốc** Hồ sơ DPIA và Hồ sơ Đánh giá tác động chuyển dữ liệu ra nước ngoài cho Cục A05 kể từ ngày bắt đầu xử lý/chuyển dữ liệu.
- **11 ngày làm việc**: Thời hạn Cục A05 thẩm định và phản hồi hồ sơ.
- **6 tháng / 10 ngày**: Cập nhật hồ sơ DPIA định kỳ mỗi **6 tháng** (nếu có thay đổi) hoặc thông báo trong vòng **10 ngày** khi có thay đổi lớn.
- **Mức phạt hành chính tối đa**: Lên đến **5% doanh thu năm trước liền kề tại Việt Nam** hoặc **3 tỷ đồng** (3.000.000.000 VNĐ) đối với các hành vi vi phạm nghiêm trọng.
