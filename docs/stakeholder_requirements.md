# STAKEHOLDER REQUIREMENTS & BUSINESS QUESTION MATRIX

Tài liệu này mô phỏng quá trình tiếp nhận yêu cầu từ 7 nhóm Stakeholder và chuyển hóa thành các câu hỏi phân tích cụ thể.  
**Phân loại phân tích:**
- **Descriptive:** Điều gì đã xảy ra?
- **Diagnostic:** Những yếu tố nào liên quan đến kết quả đó?
- **Prescriptive:** Doanh nghiệp nên thực hiện hành động nào?

---

## Business Question Matrix

| Question ID | Stakeholder | Business Question | Analytics Type | Required Data | Required KPI | Analysis Method | Visualization | Expected Deliverable | Priority |
|---|---|---|---|---|---|---|---|---|---|
| **BQ-01** | CEO | Tổng GMV, tổng đơn hàng, đơn giao thành công và AOV toàn giai đoạn là bao nhiêu? | Descriptive | `orders`, `order_items` | GMV, Total Orders, Delivered Orders, AOV | SQL Aggregation, DAX | KPI Cards | Page 01: Executive Overview | High |
| **BQ-02** | CEO | Xu hướng tăng trưởng GMV và đơn hàng theo tháng (MoM) diễn biến thế nào? | Descriptive | `orders`, `order_items` | Monthly GMV, MoM Growth % | SQL CTE + `LAG()`, Time Series | Line & Column Chart | Page 01 & EDA Report | High |
| **BQ-03** | CEO | Tỷ trọng trạng thái đơn hàng (delivered, canceled, unavailable...) phân bố ra sao? | Descriptive | `orders` | Order Status Distribution, Cancellation Rate | SQL `GROUP BY` | Bar Chart | Page 01: Executive Overview | High |
| **BQ-04** | Sales Manager | Top 10 danh mục sản phẩm đóng góp GMV và số lượng bán cao nhất là gì? | Descriptive | `order_items`, `products`, `category_translation` | GMV by Category, Items Sold | SQL `JOIN` + `RANK()` | Horizontal Bar Chart | Page 02: Sales & Product | High |
| **BQ-05** | Sales Manager | Danh mục sản phẩm có tuân theo quy luật Pareto (80/20) không? | Diagnostic | `order_items`, `products`, `category_translation` | Cumulative GMV % (ABC Analysis) | SQL Window `SUM() OVER` | Pareto Chart (Combo) | Page 02 & `08_product_analysis.sql` | High |
| **BQ-06** | Sales Manager | Khách hàng thường mua sắm vào ngày nào trong tuần và khung giờ nào? | Descriptive | `orders`, `order_items` | Orders & GMV by Day/Hour | SQL Date Functions, Heatmap | Matrix / Bar Chart | Page 02 & EDA Report | Medium |
| **BQ-07** | Marketing Manager | Tỷ lệ khách hàng quay lại mua hàng (Repeat Purchase Rate) là bao nhiêu? | Descriptive | `orders`, `customers` | Unique Customers, Repeat Customers, Repeat Rate | `COUNT(DISTINCT customer_unique_id)` | KPI Card + Donut/Bar | Page 03: Customer Analytics | High |
| **BQ-08** | Marketing Manager | Các nhóm khách hàng theo mô hình RFM phân bố ra sao và nhóm nào tạo giá trị lớn nhất? | Diagnostic | `orders`, `order_items`, `customers` | Recency, Frequency, Monetary, Segment % | Python & SQL `NTILE` RFM | Treemap / Bar Chart | Page 03 & `07_customer_rfm_analysis.ipynb` | High |
| **BQ-09** | Marketing Manager | Tỷ lệ giữ chân khách hàng theo tháng (Cohort Retention) thay đổi thế nào sau lần mua đầu? | Diagnostic | `orders`, `customers` | Cohort Retention Rate % | Python & SQL Cohort Matrix | Cohort Heatmap | Page 03 & EDA Report | High |
| **BQ-10** | Marketing Manager | Khách hàng và doanh thu tập trung ở những bang/thành phố nào? | Descriptive | `customers`, `orders`, `order_items` | GMV & Customers by State | SQL `GROUP BY` | Filled Map / Bar Chart | Page 01 & Page 03 | High |
| **BQ-11** | Operations Manager | Thời gian xác nhận đơn (`approved`) và bàn giao vận chuyển mất trung bình bao lâu? | Descriptive | `orders` | Avg Approval Time, Carrier Handover Time | DateDiff (Hours/Days) | KPI Cards + Histogram | Page 04 & `12_logistics_analysis.sql` | High |
| **BQ-12** | Logistics Manager | Thời gian giao hàng thực tế, tỷ lệ giao đúng hạn và giao trễ toàn sàn là bao nhiêu? | Descriptive | `orders` | Avg/Median Delivery Days, On-time %, Late % | Date comparison (Calendar day) | KPI Cards + Line Trend | Page 04: Logistics | High |
| **BQ-13** | Logistics Manager | Những bang và danh mục sản phẩm nào có tỷ lệ giao hàng trễ cao nhất? | Diagnostic | `orders`, `customers`, `order_items`, `products` | Late Delivery Rate by State/Category | SQL Multi-table Aggregation | Bar Chart / Matrix | Page 04: Logistics | High |
| **BQ-14** | Logistics Manager | Phí vận chuyển chiếm tỷ trọng bao nhiêu trên giá trị đơn hàng và phân bố theo bang thế nào? | Diagnostic | `order_items`, `orders`, `customers` | Freight-to-Merchandise Ratio, Avg Freight | SQL + Python Correlation | Scatter / Bar Chart | Page 04 & EDA Report | Medium |
| **BQ-15** | Customer Service Manager | Phân phối điểm đánh giá (1–5 sao) và tỷ lệ đánh giá tiêu cực là bao nhiêu? | Descriptive | `reviews`, `orders` | Avg Review Score, Negative Review % | SQL `GROUP BY` | Bar Chart + KPI Card | Page 04: Satisfaction | High |
| **BQ-16** | Customer Service Manager | Đơn hàng giao trễ có điểm đánh giá thấp hơn bao nhiêu so với đơn giao đúng hạn? | Diagnostic | `orders`, `reviews` | Avg Score (Late vs On-time), Correlation | Hypothesis Test / Group Comparison | Clustered Bar / Boxplot | Page 04 & `08_statistical_analysis.ipynb` | High |
| **BQ-17** | Marketplace Manager | Doanh thu trên sàn có tập trung vào một nhóm nhỏ nhà bán hàng không? | Diagnostic | `order_items`, `sellers`, `orders` | Seller GMV Share, Top Sellers Rank | SQL Window `NTILE` / `RANK()` | Pareto / Bar Chart | `10_seller_analysis.sql` & Page 05 | Medium |
| **BQ-18** | Marketplace Manager | Những nhà bán hàng nào có tỷ lệ giao trễ hoặc đánh giá thấp cần cảnh báo? | Prescriptive | `order_items`, `orders`, `sellers`, `reviews` | Seller Late Rate, Avg Review (có lưu ý đơn đa seller) | SQL Filtering (`HAVING` min orders) | Risk Matrix Table | `recommendations.md` & Page 05 | Medium |
| **BQ-19** | Operations / Finance | Các phương thức thanh toán nào phổ biến nhất và đối chiếu với tổng giá trị đơn hàng có khớp không? | Descriptive | `payments`, `orders`, `order_items` | Payment Value by Type, Avg Installments | SQL Reconciliation | Bar Chart | `11_payment_analysis.sql` & Page 06 | Medium |
| **BQ-20** | All Stakeholders | Dựa trên các điểm nghẽn phát hiện, doanh nghiệp nên ưu tiên hành động nào để cải thiện CSAT và doanh thu? | Prescriptive | Tổng hợp từ BQ-01 đến BQ-19 | Action Plan (Priority, Impact, Owner) | Root-cause Synthesis | Action Plan Table | `reports/recommendations.md` | High |
