# PROJECT CHARTER: E-COMMERCE BUSINESS PERFORMANCE ANALYSIS

## 1. Thông tin chung
- **Tên dự án (EN):** E-commerce Business Performance Analysis – End-to-End Data Analytics Project
- **Tên dự án (VI):** Phân tích hiệu quả kinh doanh, hành vi khách hàng và hiệu suất vận hành trên nền tảng thương mại điện tử
- **Vai trò thực hiện:** Data Analyst Intern (Bộ phận Business Intelligence – Bối cảnh mô phỏng)
- **Thời gian dự kiến:** 4–6 tuần (hoặc MVP 14–21 ngày)
- **Nguồn dữ liệu:** Brazilian E-Commerce Public Dataset by Olist (Kaggle, ~100.000 đơn hàng giai đoạn 2016–2018)
- **Lưu ý bối cảnh:** Đây là dự án Portfolio cá nhân sử dụng bộ dữ liệu công khai trong bối cảnh doanh nghiệp giả định, không phải dự án thực tế do Olist hoặc Shopee giao.

---

## 2. Business Problem (Vấn đề kinh doanh)
Doanh nghiệp thương mại điện tử đang sở hữu lượng lớn dữ liệu giao dịch rời rạc qua nhiều khâu (đơn hàng, chi tiết sản phẩm, khách hàng, nhà bán hàng, thanh toán, vận chuyển và đánh giá) nhưng **thiếu một hệ thống báo cáo tập trung và chuẩn hóa KPI**. Điều này dẫn đến các vấn đề:
1. Ban lãnh đạo chưa có cái nhìn tổng thể và nhất quán về tăng trưởng doanh thu (GMV) và số lượng đơn hàng theo thời gian, danh mục, khu vực.
2. Bộ phận Marketing chưa phân nhóm được khách hàng theo giá trị (RFM) và chưa đo lường được mức độ quay lại mua hàng (Retention / Repeat Purchase).
3. Bộ phận Vận hành và CSKH gặp khó khăn trong việc xác định nguyên nhân giao hàng trễ và mức độ ảnh hưởng của thời gian giao hàng đến điểm đánh giá (Review Score).
4. Bộ phận Quản lý Sàn chưa đánh giá được mức độ tập trung doanh thu và hiệu suất giao hàng của từng nhà bán hàng (Sellers).

---

## 3. Project Objectives (Mục tiêu dự án)
1. Thiết kế luồng xử lý dữ liệu chuẩn hóa (Raw $\rightarrow$ Cleaned $\rightarrow$ MySQL Staging/Core $\rightarrow$ Analytical Views $\rightarrow$ Power BI).
2. Xây dựng bộ từ điển dữ liệu (Data Dictionary) và bộ từ điển chỉ số (KPI Dictionary) thống nhất, tránh sai lệch số liệu giữa các bộ phận.
3. Thực hiện phân tích SQL chuyên sâu ($\ge$ 40 câu hỏi nghiệp vụ) và EDA bằng Python để phát hiện vấn đề vận hành và hành vi khách hàng.
4. Xây dựng mô hình **Star Schema** và **4 trang Dashboard Power BI cốt lõi** phục vụ ra quyết định cho các Stakeholder.
5. Rút trích **Business Insights** có bằng chứng số liệu và đề xuất **Recommendations** khả thi.

---

## 4. Phạm vi dự án (Project Scope)

### In-Scope (Trong phạm vi thực hiện)
- Phân tích mô tả (*Descriptive*), chẩn đoán (*Diagnostic*) và đề xuất hành động (*Prescriptive*) trên dữ liệu lịch sử 2016–2018.
- Làm sạch, biến đổi và kiểm chứng chất lượng dữ liệu bằng Python (`Pandas`, `NumPy`, `Logging`).
- Thiết kế CSDL quan hệ MySQL 8.x (Staging + Core + Views) và Pipeline ETL có thể chạy lại (*idempotent*).
- Phân tích SQL, EDA, RFM Segmentation và Cohort Retention Analysis.
- Xây dựng Data Model (Star Schema), DAX Measures và 4 trang Dashboard chính trong Power BI (có thể mở rộng thêm 2 trang nâng cao sau khi xong MVP).
- Đối chiếu KPI chéo giữa Python, MySQL, Excel và Power BI.

### Out-of-Scope (Ngoài phạm vi thực hiện)
- Không xây dựng ứng dụng Web hoặc hệ thống giao dịch thời gian thực.
- Không triển khai các mô hình Machine Learning phức tạp (như hệ thống gợi ý sản phẩm hay dự báo chuỗi thời gian nâng cao) để giữ đúng trọng tâm Data Analytics & BI.
- **Không tính Lợi nhuận (Profit), Biên lợi nhuận (Profit Margin), ROI, ROAS hoặc CAC** do bộ dữ liệu không có thông tin giá vốn hàng bán (COGS), chi phí vận hành nội bộ và chi phí marketing.

---

## 5. Stakeholders (Các bên liên quan)

| STT | Stakeholder | Mối quan tâm chính | Câu hỏi kinh doanh điển hình | Đầu ra phục vụ |
|---|---|---|---|---|
| 1 | **CEO** | Tổng quan hiệu quả kinh doanh & tăng trưởng | Tổng GMV, số đơn hàng, AOV và tăng trưởng MoM thay đổi ra sao? | Page 01: Executive Overview |
| 2 | **Sales Manager** | Doanh thu theo danh mục, sản phẩm & thời điểm | Top danh mục nào đóng góp doanh thu chính? Khung giờ/ngày nào bán chạy? | Page 02: Sales & Product |
| 3 | **Marketing Manager** | Hành vi mua sắm, giữ chân & phân khúc khách hàng | Tỷ lệ khách quay lại là bao nhiêu? Nhóm khách hàng nào có giá trị cao nhất? | Page 03: Customer Analytics + RFM/Cohort |
| 4 | **Operations Manager** | Hiệu suất xử lý đơn hàng & tỷ lệ hủy/lỗi | Thời gian xác nhận đơn mất bao lâu? Tỷ lệ đơn hủy hoặc không khả dụng là bao nhiêu? | Page 01 & Page 04 |
| 5 | **Logistics Manager** | Thời gian giao nhận, giao trễ & phí vận chuyển | Khu vực/bang nào có tỷ lệ giao trễ cao nhất? Phí ship chiếm tỷ trọng bao nhiêu? | Page 04: Logistics & Satisfaction |
| 6 | **Customer Service Manager** | Mức độ hài lòng & nguyên nhân đánh giá thấp | Giao hàng trễ ảnh hưởng thế nào đến điểm đánh giá 1–2 sao? | Page 04: Logistics & Satisfaction |
| 7 | **Marketplace Manager** | Hiệu suất & rủi ro tập trung nhà bán hàng | Doanh thu có phụ thuộc vào nhóm nhỏ Seller không? Seller nào giao trễ nhiều? | Page 05: Seller Performance (Mở rộng) |

---

## 6. Rủi ro, Giả định & Giới hạn sơ bộ
- **Rủi ro kỹ thuật:** Tính trùng doanh thu (*Fan-out*) khi JOIN bảng 1-nhiều (`orders` – `order_items` – `payments` – `reviews`). *Biện pháp:* Kiểm soát chặt Data Grain ở từng truy vấn và thiết kế Star Schema chuẩn.
- **Giới hạn dữ liệu:** Dữ liệu chỉ phản ánh giao dịch tại Brazil giai đoạn 2016–2018; một số tháng đầu/cuối có thể không đủ ngày trong tháng nên cần lưu ý khi tính tăng trưởng MoM/YoY.
- **Giả định:** Đơn vị tiền tệ mặc định là BRL (Brazilian Real); `customer_unique_id` đại diện cho một khách hàng duy nhất trên sàn.

---

## 7. Tiêu chí thành công (Success Criteria)
1. **Tính toàn vẹn & tái lập:** Pipeline ETL chạy lại không tạo dữ liệu trùng; không sửa file Raw gốc.
2. **Độ chính xác số liệu:** Sai số KPI giữa Python, MySQL, Excel và Power BI bằng 0 (hoặc giải thích được do làm tròn).
3. **Chất lượng Dashboard:** Hoàn thành 4 trang Dashboard MVP theo chuẩn 16:9, trực quan, dễ đọc, đầy đủ Slicer & Drill-down.
4. **Giá trị nghiệp vụ:** Đưa ra được các Business Insights có bằng chứng dữ liệu cụ thể và Action Plan gắn với từng Stakeholder.
