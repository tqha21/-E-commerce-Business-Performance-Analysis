# POWER BI DASHBOARD DESIGN (4 CORE MVP PAGES)

- **Kích thước chuẩn:** 16:9 (1280 x 720 px)
- **Bảng màu Corporate:** Navy `#1B365D` (Primary), Slate Blue `#4A777A` (Secondary), Coral Red `#D9534F` (Alert / Late Delivery), Emerald `#2E8B57` (Positive / On-time), Neutral Gray `#F4F6F9` (Canvas background).
- **Slicers chung (Top/Left Panel):** Date Range (`DimDate[Date]`), Customer State (`DimCustomers[customer_state]`), Product Category (`DimProducts[product_category_name_english]`).

---

## PAGE 01: EXECUTIVE OVERVIEW
- **KPI Cards (Top Row):** `Total GMV`, `Delivered Orders`, `Unique Customers`, `AOV (Delivered)`, `MoM GMV Growth %`, `On-time Delivery Rate %`, `Average Review Score`.
- **Visuals:**
  1. **Line & Clustered Column Chart:** Monthly GMV (Column) & Delivered Orders (Line) theo `DimDate[MonthYear]`.
  2. **Horizontal Bar Chart:** Top 10 Product Categories theo `Total GMV`.
  3. **Horizontal Bar Chart / Filled Map:** `Total GMV` theo `customer_state`.
  4. **Bar Chart:** Order Status Distribution (`Total Orders` theo `order_status`).

## PAGE 02: SALES & PRODUCT PERFORMANCE
- **KPI Cards:** `Total GMV`, `Total Items Sold`, `AOV`, `Total Freight`.
- **Visuals:**
  1. **Combo Chart (Pareto):** `Total GMV` (Columns) & Cumulative GMV % (Line) theo Category.
  2. **Matrix / Heatmap:** Orders theo `DayOfWeek` và `Hour`.
  3. **Table:** Top Products / Categories với Conditional Formatting cho `Total GMV` và `Items Sold`.

## PAGE 03: CUSTOMER ANALYTICS
- **KPI Cards:** `Unique Customers`, `Repeat Customers`, `Repeat Purchase Rate %`, `Average Order Value`.
- **Visuals:**
  1. **Bar Chart:** Phân bổ khách hàng & GMV theo nhóm RFM (import từ `customer_rfm.csv` hoặc tính từ model).
  2. **Matrix (Cohort Heatmap):** Tỷ lệ giữ chân khách hàng theo `Cohort Month` x `Cohort Index`.
  3. **Bar Chart:** Top 10 Bang có số lượng `Unique Customers` lớn nhất.

## PAGE 04: LOGISTICS & CUSTOMER SATISFACTION
- **KPI Cards:** `Average Delivery Days`, `On-time Delivery Rate %`, `Late Delivery Rate %`, `Cancellation Rate %`, `Average Review Score`, `Negative Review Rate %`.
- **Visuals:**
  1. **Clustered Bar Chart:** So sánh `Average Review Score` giữa đơn **On-time** vs **Late**.
  2. **Bar Chart:** `Late Delivery Rate %` theo `customer_state` (kèm Conditional Formatting đỏ cho bang trễ cao).
  3. **Bar Chart:** `Freight to GMV Ratio %` theo `customer_state`.
  4. **Bar Chart:** Review Score Distribution (1 đến 5 sao).
