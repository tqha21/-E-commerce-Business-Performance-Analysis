# EXECUTIVE SUMMARY

## 1. Business Problem
Doanh nghiệp thương mại điện tử cần một hệ thống báo cáo tập trung để theo dõi tăng trưởng doanh thu (GMV), hành vi mua lặp lại của khách hàng, hiệu suất vận hành giao nhận và tác động của giao hàng trễ đến mức độ hài lòng (Review Score).

## 2. Project Objectives & Methodology
- **Dataset:** Brazilian E-Commerce Public Dataset by Olist (**99.441 đơn hàng**, 9 bảng quan hệ, giai đoạn 2016–2018).
- **Pipeline:** Raw CSV $\rightarrow$ Python (`Pandas`, `SciPy`, `Logging`, `Pytest`) $\rightarrow$ MySQL 8.x (Staging & Core 3NF + Analytical Views) $\rightarrow$ Power BI (Star Schema + DAX) $\rightarrow$ Excel KPI Reconciliation.
- **Nguyên tắc kiểm soát:** Phân tách GMV (`price`), Freight Value và Payment Value; dùng `customer_unique_id` cho phân tích khách hàng; so sánh ngày lịch cho quy tắc giao hàng trễ (`00:00:00` rule).

## 3. Key Verified Findings (Từ dữ liệu thực tế)
- **Sales & Growth:**
  - Tổng đơn hàng: **99.441** | Đơn giao thành công (`delivered`): **96.478** | Tỷ lệ hủy (`canceled`): **0,63%** (625 đơn).
  - **Total GMV (Delivered):** **13.221.498,11 BRL** | **AOV:** **137,04 BRL** | **Total Freight:** **2.198.275,64 BRL** (chiếm **16,63%** GMV).
- **Product & Geography Concentration:**
  - Quy luật Pareto: **18 / 74 danh mục** (~24,3%) đóng góp **80%** tổng GMV; dẫn đầu là `health_beauty` (1,23M BRL), `watches_gifts` (1,17M BRL) và `bed_bath_table` (1,02M BRL).
  - Bang **SP** (São Paulo) đóng góp **38,32%** tổng GMV toàn sàn.
- **Customer Retention:**
  - Trong **93.358** khách hàng duy nhất có đơn giao thành công, chỉ có **2.801** khách hàng quay lại mua lần 2 trở lên (**Repeat Purchase Rate = 3,00%**).
- **Logistics & CSAT:**
  - Thời gian giao hàng trung bình: **12,56 ngày** (Trung vị: **10,22 ngày**); Tỷ lệ giao đúng hạn: **93,23%**, giao trễ: **6,77%**. Bang có tỷ lệ giao trễ cao nhất ($\ge 100$ đơn) là **AL** (**21,41%**).
  - Điểm đánh giá trung bình toàn sàn đạt **4,09 / 5,0**. Tuy nhiên, đơn giao trễ có điểm trung bình giảm mạnh từ **4,29** (đúng hạn) xuống **2,27** (trễ), và tỷ lệ đánh giá tiêu cực (1–2 sao) tăng vọt từ **9,28%** lên **62,41%** ($p < 0,0001$, Mann-Whitney U).

## 4. Top Recommendations
1. **Giảm tỷ lệ giao trễ tại các bang trọng điểm (như AL):** Thiết lập cảnh báo SLA bàn giao đơn và điều chỉnh thuật toán ước tính ngày giao sát thực tế hơn.
2. **Tăng tỷ lệ mua lại từ mức 3,00%:** Triển khai chiến dịch voucher đơn thứ 2 trong vòng 30–60 ngày cho nhóm khách hàng mới ở các danh mục chủ lực.
3. **Giám sát Seller & Phí vận chuyển:** Tối ưu chính sách trợ giá vận chuyển theo AOV cho danh mục nhóm A tại các khu vực xa.

## 5. Limitations
- Không có dữ liệu giá vốn (COGS) hoặc chi phí marketing nên không tính Profit, ROI, ROAS, CAC.
- Đánh giá (`order_reviews`) ở cấp đơn hàng (`order_id`), không tách riêng cho từng Seller trong đơn đa nhà bán hàng.
