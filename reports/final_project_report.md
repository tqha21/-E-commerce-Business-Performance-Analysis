# FINAL PROJECT REPORT: E-COMMERCE BUSINESS PERFORMANCE ANALYSIS

1. **Introduction & Business Background:** Bối cảnh doanh nghiệp TMĐT, mục tiêu xây dựng hệ thống BI tập trung trên dữ liệu Olist (2016–2018, 99.441 đơn hàng).
2. **Scope & Stakeholder Requirements:** Xem [project_charter.md](../docs/project_charter.md) và [stakeholder_requirements.md](../docs/stakeholder_requirements.md).
3. **Data Architecture & Dictionary:** Xem [data_architecture.md](../docs/data_architecture.md) và [data_dictionary.md](../docs/data_dictionary.md).
4. **Data Cleaning, Transformation & Quality:**
   - Đã chạy `src/run_pipeline.py` trên toàn bộ 9 bảng: **11/11 Data Quality checks PASS** ([data_quality_report.csv](data_quality_report.csv)).
   - Bảo toàn 100% tổng giá trị hàng hóa Raw vs Cleaned (**13.591.643,70 BRL**, sai số `0.0`).
   - Loại bỏ **261.831** dòng tọa độ trùng lặp hoàn toàn trong `geolocation` (`1.000.163` $\rightarrow$ `738.332`); giữ lại **610** sản phẩm thiếu danh mục và gán `'unknown'` ([cleaning_log.csv](cleaning_log.csv)).
5. **Database Design & SQL Analysis:** Xem `sql/01` đến `sql/16`.
6. **Exploratory Analysis, RFM & Cohort:** Xem `notebooks/06` đến `notebooks/08` và 5 biểu đồ trong `images/charts/`.
7. **Power BI Star Schema & DAX:** Xem [data_model.md](../powerbi/data_model.md), [dax_measures.md](../powerbi/dax_measures.md), [dashboard_design.md](../powerbi/dashboard_design.md).
8. **KPI Verification Summary (Từ dữ liệu Python đã kiểm chứng — sẵn sàng đối chiếu với MySQL / Excel / Power BI):**

| KPI | Python (Verified) | MySQL | Excel | Power BI | Notes |
|---|---:|---|---|---|---|
| Total Orders | 99,441 | Run `sql/07` | Pivot Check | Card | Toàn bộ trạng thái |
| Delivered Orders | 96,478 | Run `sql/07` | Pivot Check | Card | `order_status = 'delivered'` |
| Total GMV (Delivered) | 13,221,498.11 BRL | Run `sql/07` | Pivot Check | Card | Tách biệt Freight (2,198,275.64 BRL) |
| AOV (Delivered) | 137.04 BRL | Run `sql/07` | Formula | Card | GMV / Delivered Orders |
| Unique Customers (Delivered) | 93,358 | Run `sql/09` | Distinct | Card | Dùng `customer_unique_id` |
| Repeat Purchase Rate | 3.00% (2,801) | Run `sql/09` | Pivot Check | Card | `frequency >= 2` |
| Late Delivery Rate | 6.77% | Run `sql/12` | Formula | Card | Quy tắc ngày lịch `00:00:00` |
| Avg Review Score (On-time vs Late) | 4.29 vs 2.27 | Run `sql/13` | Pivot Check | Chart | Mann-Whitney $p < 0.0001$ |

9. **Business Insights & Recommendations:** Xem [business_insights.md](business_insights.md) và [recommendations.md](recommendations.md).
10. **Limitations & Future Improvements:** Xem [assumptions_and_limitations.md](../docs/assumptions_and_limitations.md).
