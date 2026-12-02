# EXECUTIVE SUMMARY

> **Execution Status:** Khung báo cáo đã hoàn thiện; các chỉ số `[Pending CSV Execution]` sẽ được điền sau khi chạy `python -m src.run_pipeline` và các truy vấn SQL trên 9 file CSV Olist.

## 1. Business Problem
Doanh nghiệp thương mại điện tử cần một hệ thống báo cáo tập trung để theo dõi tăng trưởng doanh thu (GMV), hành vi mua lặp lại của khách hàng, hiệu suất vận hành giao nhận và tác động của giao hàng trễ đến mức độ hài lòng (Review Score).

## 2. Project Objectives & Methodology
- **Dataset:** Brazilian E-Commerce Public Dataset by Olist (~100.000 đơn hàng, 2016–2018).
- **Pipeline:** Raw CSV $\rightarrow$ Python (`Pandas`, `Logging`, `Pytest`) $\rightarrow$ MySQL 8.x (Staging & Core 3NF + Analytical Views) $\rightarrow$ Power BI (Star Schema + DAX) $\rightarrow$ Excel KPI Reconciliation.
- **Nguyên tắc kiểm soát:** Phân tách GMV (`price`), Freight Value và Payment Value; dùng `customer_unique_id` cho phân tích khách hàng; so sánh ngày lịch cho quy tắc giao hàng trễ.

## 3. Key Findings (Cập nhật sau khi chạy dữ liệu thực tế)
- **Sales & Growth:** Tổng GMV = `[Pending]`, Tổng đơn giao thành công = `[Pending]`, AOV = `[Pending]`.
- **Customer Retention:** Tỷ lệ khách quay lại (Repeat Purchase Rate) = `[Pending]`.
- **Logistics & CSAT:** Tỷ lệ giao trễ = `[Pending]`; Điểm đánh giá trung bình đơn đúng hạn vs. đơn trễ = `[Pending]`.

## 4. Top Recommendations
1. **Giảm tỷ lệ giao trễ tại các bang trọng điểm:** Tối ưu thời gian bàn giao cho đơn vị vận chuyển và cảnh báo sớm các Seller có tỷ lệ trễ cao.
2. **Tăng tỷ lệ mua lại (Retention):** Triển khai chiến dịch chăm sóc riêng cho nhóm khách hàng có giá trị cao trong phân khúc RFM.
3. **Chuẩn hóa cảnh báo Seller:** Giám sát nhóm Seller tập trung doanh thu cao nhưng có tỷ lệ đánh giá 1–2 sao vượt ngưỡng.

## 5. Limitations
- Không có dữ liệu giá vốn (COGS) hoặc chi phí marketing nên không tính Profit, ROI, ROAS, CAC.
- Đánh giá (`order_reviews`) ở cấp đơn hàng (`order_id`), không tách riêng cho từng Seller trong đơn đa nhà bán hàng.
