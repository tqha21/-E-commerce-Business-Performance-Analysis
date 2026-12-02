# BUSINESS INSIGHTS

Tài liệu áp dụng cấu trúc chuẩn: **Observation $\rightarrow$ Evidence $\rightarrow$ Interpretation $\rightarrow$ Business Impact $\rightarrow$ Recommendation $\rightarrow$ Monitoring KPI**.  
*(Lưu ý: Mọi số liệu `[Pending]` chỉ được điền sau khi chạy `sql/07..15` và `notebooks/06..08` trên dữ liệu CSV thật).*

---

## INS-01: Tác động của giao hàng trễ đến điểm đánh giá khách hàng (Logistics & CSAT)
- **Business Question:** `BQ-16` — Đơn hàng giao trễ có điểm đánh giá thấp hơn bao nhiêu so với đơn giao đúng hạn?
- **Observation & Evidence:** `[Pending: Avg Review Score On-time vs Late, Negative Review % từ sql/13_review_analysis.sql và Mann-Whitney p-value từ notebooks/08_statistical_analysis.ipynb]`
- **Interpretation:** Thời gian giao hàng thực tế vượt ngày dự kiến làm giảm mạnh trải nghiệm khách hàng (tương quan thống kê, không tự khẳng định nhân quả đơn tuyến nếu có yếu tố chất lượng sản phẩm đi kèm).
- **Business Impact:** Gia tăng đánh giá 1–2 sao làm giảm uy tín sàn và khả năng quay lại của khách hàng mới.
- **Recommendation:** Rút ngắn thời gian bàn giao vận chuyển (`carrier_handover_days`) và điều chỉnh thuật toán ước tính ngày giao (`estimated_delivery_date`) sát thực tế hơn ở các bang xa.
- **Monitoring KPI:** `Late Delivery Rate %`, `Negative Review Rate %`, `Average Delivery Days`.

---

## INS-02: Tỷ lệ khách hàng quay lại mua hàng (Customer Retention)
- **Business Question:** `BQ-07`, `BQ-08`, `BQ-09` — Repeat Purchase Rate và phân khúc RFM phân bố ra sao?
- **Observation & Evidence:** `[Pending: Repeat Purchase Rate % và phân bố RFM từ sql/09_customer_analysis.sql và sql/14_rfm_analysis.sql]`
- **Interpretation:** Đánh giá mức độ phụ thuộc của sàn vào khách hàng mua một lần (*One-time buyers*) so với nhóm *Champions / Loyal*.
- **Business Impact:** Chi phí thu hút khách mới luôn cao hơn giữ chân khách cũ; tỷ lệ lặp lại thấp tạo áp lực tăng trưởng dài hạn.
- **Recommendation:** Thiết kế chương trình ưu đãi cho đơn hàng thứ 2 trong vòng 30–60 ngày sau lần mua đầu ở các danh mục có tần suất lặp lại cao.
- **Monitoring KPI:** `Repeat Purchase Rate %`, `Cohort Retention Rate %` (Month 1, Month 2, Month 3).

---

## INS-03: Mức độ tập trung doanh thu theo Danh mục & Bang (Pareto & Geography)
- **Business Question:** `BQ-05`, `BQ-10` — Danh mục và khu vực nào đóng góp phần lớn GMV?
- **Observation & Evidence:** `[Pending: Top Categories ABC tier từ sql/08_product_analysis.sql và Top States từ sql/09_customer_analysis.sql]`
- **Interpretation:** Xác định nhóm danh mục lõi (Nhóm A chiếm ~80% GMV) và các bang có tỷ trọng phí vận chuyển cao (`Freight-to-GMV Ratio`).
- **Business Impact:** Tập trung nguồn lực vận hành và tồn kho cho nhóm A mang lại hiệu quả cao nhất.
- **Recommendation:** Tối ưu chính sách freeship/trợ giá vận chuyển có điều kiện theo AOV tại các bang có `Freight-to-GMV Ratio` cao.
- **Monitoring KPI:** `Category GMV Contribution %`, `Freight-to-GMV Ratio %`.
