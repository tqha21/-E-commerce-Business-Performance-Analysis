# BUSINESS REQUIREMENTS DOCUMENT (BRD)
**Dự án:** E-commerce Business Performance Analysis  
**Phiên bản:** 1.0  
**Trạng thái:** Approved for Execution  

---

## 1. Business Background (Bối cảnh nghiệp vụ)
Doanh nghiệp vận hành sàn thương mại điện tử kết nối người mua và nhiều nhà bán hàng (Marketplace). Dữ liệu giao dịch được lưu trữ qua 9 bảng khác nhau (đơn hàng, chi tiết sản phẩm, khách hàng, nhà bán hàng, thanh toán, đánh giá, địa lý, danh mục). Hiện tại, dữ liệu chưa được hợp nhất thành kho dữ liệu phân tích chuẩn hóa, khiến ban lãnh đạo và các trưởng bộ phận không thể theo dõi hiệu suất kinh doanh theo thời gian thực hoặc đánh giá tác động của vận chuyển đến sự hài lòng của khách hàng.

*(Lưu ý: Bối cảnh giả định phục vụ phân tích trên bộ dữ liệu công khai Brazilian E-Commerce Public Dataset by Olist giai đoạn 2016–2018).*

---

## 2. Business Problem (Vấn đề kinh doanh)
1. **Thiếu chuẩn hóa KPI doanh thu:** Chưa tách bạch rõ ràng giữa Gross Merchandise Value (GMV - giá trị hàng hóa), Freight Value (phí vận chuyển) và Payment Value (tổng tiền thanh toán), dễ dẫn đến sai lệch báo cáo.
2. **Nguy cơ tính trùng dữ liệu (Fan-out):** Một đơn hàng có thể gồm nhiều sản phẩm (`order_items`), nhiều lượt thanh toán (`payments`) và nhiều đánh giá (`reviews`). Việc gộp bảng thiếu kiểm soát làm nhân bản doanh thu.
3. **Thiếu bức tranh giữ chân khách hàng:** Chưa phân biệt `customer_id` (mã theo từng đơn) và `customer_unique_id` (mã định danh khách hàng thực tế), dẫn đến không đo lường được tỷ lệ mua lại (Repeat Purchase Rate) và phân khúc RFM.
4. **Điểm nghẽn vận hành & CSKH:** Chưa lượng hóa được mức độ giao hàng trễ theo bang/danh mục/nhà bán hàng và mối liên hệ giữa giao hàng trễ với điểm đánh giá thấp (1–2 sao).

---

## 3. Business Objectives (Mục tiêu kinh doanh)
1. Chuẩn hóa mô hình dữ liệu quan hệ (MySQL) và mô hình phân tích (Star Schema) loại bỏ hoàn toàn lỗi tính trùng doanh thu.
2. Xây dựng bộ **KPI Dictionary** thống nhất cho 7 nhóm chỉ số (Sales, Product, Customer, Seller, Logistics, Payment, Satisfaction).
3. Cung cấp tối thiểu 40 truy vấn SQL nghiệp vụ và báo cáo EDA chuyên sâu bằng Python.
4. Phân khúc khách hàng bằng **RFM** và phân tích giữ chân theo **Cohort Retention**.
5. Xây dựng **Power BI Dashboard (4 trang MVP)** cho phép lọc động theo thời gian, bang, danh mục và trạng thái đơn hàng.
6. Đề xuất các hành động cải thiện vận hành, danh mục sản phẩm và chăm sóc khách hàng dựa trên bằng chứng dữ liệu.

---

## 4. Functional Requirements (Yêu cầu chức năng)
- **FR-01:** Hệ thống ETL Python đọc 9 file CSV từ `data/raw/`, làm sạch, chuẩn hóa kiểu dữ liệu, ghi log lỗi vào `data/rejected/` và nạp vào MySQL (`staging` $\rightarrow$ `core`).
- **FR-02:** Pipeline phải hỗ trợ chạy lại (*idempotent*) mà không làm trùng lặp bản ghi hay mất khóa ngoại.
- **FR-03:** CSDL MySQL cung cấp các Analytical Views chuẩn hóa làm nguồn cho Power BI.
- **FR-04:** Dashboard Power BI hỗ trợ Slicers (Date, State, Category, Order Status), Drill-down, Custom Tooltips và Cross-filtering.
- **FR-05:** Mọi KPI cốt lõi phải được đối chiếu khớp giữa Python, MySQL, Excel và Power BI.

---

## 5. Non-Functional Requirements (Yêu cầu phi chức năng)
- **NFR-01 (Bảo mật):** Không hardcode mật khẩu database trong mã nguồn; sử dụng `.env` và đưa vào `.gitignore`.
- **NFR-02 (Khả năng truy xuất):** Dữ liệu gốc `data/raw/` chỉ đọc, mọi thao tác làm sạch đều có Cleaning Log ghi nhận số dòng trước/sau.
- **NFR-03 (Hiệu năng):** Đánh Index trên các khóa ngoại và cột thời gian thường dùng trong MySQL để truy vấn phản hồi nhanh.
- **NFR-04 (Tính trung thực):** Không suy diễn quan hệ nhân quả nếu chỉ có tương quan; không tự tạo số liệu lợi nhuận (Profit) khi thiếu dữ liệu giá vốn.

---

## 6. Reporting Requirements & Acceptance Criteria
- **Báo cáo cốt lõi:** 4 trang Dashboard 16:9 (Executive Overview, Sales & Product, Customer Analytics, Logistics & Customer Satisfaction).
- **Acceptance Criteria:**
  - Sai lệch KPI giữa 4 công cụ = 0% (hoặc giải thích được do làm tròn thập phân).
  - Không có `BLANK` hoặc lỗi `NaN` gây hiểu nhầm trên các KPI Card chính.
  - Mọi câu hỏi trong `stakeholder_requirements.md` đều có truy vấn SQL hoặc biểu đồ trả lời tương ứng.
