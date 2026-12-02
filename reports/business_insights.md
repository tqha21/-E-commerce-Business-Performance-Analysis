# BUSINESS INSIGHTS

Tài liệu áp dụng cấu trúc chuẩn: **Observation $\rightarrow$ Evidence $\rightarrow$ Interpretation $\rightarrow$ Business Impact $\rightarrow$ Recommendation $\rightarrow$ Monitoring KPI**.  
*(Toàn bộ số liệu bên dưới được trích xuất và kiểm chứng trực tiếp từ `src/analyze_and_plot.py` và `reports/verified_metrics.json`).*

---

## INS-01: Giao hàng trễ liên quan mật thiết đến sự sụt giảm nghiêm trọng điểm đánh giá (Logistics & CSAT)
- **Business Question:** `BQ-16` — Đơn hàng giao trễ có điểm đánh giá thấp hơn bao nhiêu so với đơn giao đúng hạn?
- **Observation & Evidence:**
  - Trong các đơn giao thành công có đủ ngày dự kiến và đánh giá, tỷ lệ giao trễ toàn sàn là **6,77%** (giao đúng hạn **93,23%**), thời gian giao trung bình **12,56 ngày** (trung vị **10,22 ngày**).
  - Đơn **giao đúng hạn** đạt điểm đánh giá trung bình **4,29 / 5,0** với chỉ **9,28%** đánh giá tiêu cực (1–2 sao).
  - Đơn **giao trễ** tụt xuống **2,27 / 5,0** (giảm **2,02 điểm**) và tỷ lệ đánh giá tiêu cực tăng lên **62,41%** (gấp **6,7 lần**). Kiểm định Mann-Whitney U cho thấy sự khác biệt có ý nghĩa thống kê rất cao ($p < 0,0001$).
  - Bang **AL** ghi nhận tỷ lệ giao trễ cao nhất (**21,41%**) trong nhóm các bang có $\ge 100$ đơn.
- **Interpretation:** Thời gian giao vượt cam kết là yếu tố liên quan trực tiếp nhất đến trải nghiệm tiêu cực của khách hàng (tương quan thống kê mạnh trên dữ liệu quan sát).
- **Business Impact:** Nhóm 6,77% đơn trễ tạo ra lượng lớn đánh giá 1–2 sao, kéo tụt uy tín sàn và triệt tiêu động lực quay lại của khách hàng mới.
- **Recommendation:** Thiết lập cảnh báo sớm SLA ở khâu bàn giao cho đơn vị vận chuyển (`carrier_handover_days`) và hiệu chỉnh ngày dự kiến giao tại các bang xa như AL.
- **Monitoring KPI:** `Late Delivery Rate %`, `Negative Review Rate %`, `Average Delivery Days`.

---

## INS-02: Tỷ lệ khách hàng quay lại cực thấp (3,00%) — Tăng trưởng đang phụ thuộc hoàn toàn vào khách mới
- **Business Question:** `BQ-07`, `BQ-08`, `BQ-09` — Repeat Purchase Rate phân bố ra sao?
- **Observation & Evidence:**
  - Trên tổng số **93.358** khách hàng duy nhất (`customer_unique_id`) có đơn giao thành công, chỉ có **2.801** khách hàng phát sinh từ 2 đơn hàng trở lên (**Repeat Purchase Rate = 3,00%**).
  - **97,00%** khách hàng chỉ mua đúng 1 lần trong giai đoạn quan sát 2016–2018.
- **Interpretation:** Mô hình hiện tại mang tính thu hút giao dịch một lần (*Transactional / One-time purchase*) thay vì xây dựng lòng trung thành.
- **Business Impact:** Chi phí thu hút khách hàng mới liên tục tăng cao trong khi giá trị vòng đời khách hàng bị giới hạn.
- **Recommendation:** Chạy chiến dịch tái tiếp thị (voucher đơn thứ 2 trong 30–60 ngày) nhắm vào khách hàng mua các danh mục có tính tiêu dùng lặp lại như `health_beauty`.
- **Monitoring KPI:** `Repeat Purchase Rate %`, `Cohort Retention Rate %`.

---

## INS-03: Tập trung cao theo quy luật Pareto ở Danh mục (18/74 = 80% GMV) & Địa lý (SP = 38,32%)
- **Business Question:** `BQ-05`, `BQ-10` — Danh mục và khu vực nào đóng góp phần lớn GMV?
- **Observation & Evidence:**
  - Chỉ **18 trên tổng số 74 danh mục** (~24,3%) đóng góp **80% tổng GMV** (13.221.498,11 BRL). Top 3 danh mục gồm `health_beauty` (**1.233.131,72 BRL**), `watches_gifts` (**1.166.176,98 BRL**) và `bed_bath_table` (**1.023.434,76 BRL**).
  - Về địa lý, bang **SP** (São Paulo) chiếm **38,32%** tổng GMV.
  - Phí vận chuyển toàn sàn lên tới **2.198.275,64 BRL**, tương đương **16,63%** tổng GMV. Thanh toán qua `credit_card` chiếm áp đảo **78,34%** tổng giá trị thanh toán.
- **Interpretation:** Doanh thu tập trung rõ nét vào nhóm danh mục lõi và khu vực Đông Nam (SP), trong khi gánh nặng phí vận chuyển chiếm tỷ trọng đáng kể (16,63% GMV).
- **Business Impact:** Tối ưu vận hành và tồn kho cho 18 danh mục nhóm A và khu vực SP sẽ tác động trực tiếp đến phần lớn doanh thu sàn.
- **Recommendation:** Thiết kế gói miễn phí/trợ giá vận chuyển theo ngưỡng AOV (**137,04 BRL**) cho nhóm danh mục A để kích thích tăng số lượng sản phẩm trên mỗi đơn hàng.
- **Monitoring KPI:** `Category GMV Contribution %`, `Freight-to-GMV Ratio %`, `AOV`.
