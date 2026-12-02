# PROJECT PLAN & TRACKER

## 1. Chiến lược triển khai
- **Phương pháp:** Kết hợp CRISP-DM và quy trình phát triển dự án Business Intelligence.
- **Chiến lược MVP First:** Hoàn thành toàn bộ luồng cốt lõi (Phase 01 $\rightarrow$ Phase 19 bản MVP với 4 trang Dashboard) trong 3–4 tuần đầu, sau đó mới mở rộng các phần nâng cao (Page 05–06, kiểm thử tự động nâng cao).
- **Thời lượng dự kiến:** 4–6 tuần (~2–3 giờ/ngày).

---

## 2. Lộ trình tổng thể theo tuần

| Tuần | Giai đoạn | Mục tiêu chính |
|---|---|---|
| **Tuần 1** | Phase 01 – 05 | Project Charter, Business Requirements, Environment Setup, Thu thập & Profiling 9 file CSV, Data Dictionary & ERD sơ bộ. |
| **Tuần 2** | Phase 06 – 09 | Data Cleaning, Feature Engineering, Data Validation, Thiết kế MySQL (Staging/Core/Views) & ETL Pipeline. |
| **Tuần 3** | Phase 10 – 11 | $\ge$ 40 truy vấn SQL nghiệp vụ (Basic $\rightarrow$ Advanced) & Exploratory Data Analysis (EDA) bằng Python. |
| **Tuần 4** | Phase 12 – 15 | RFM & Cohort Analysis, Star Schema Modeling, KPI Dictionary, DAX Measures & 4 trang Power BI Dashboard. |
| **Tuần 5** | Phase 16 – 17 | Business Insights, Action Plan, Testing & KPI Reconciliation (Python – MySQL – Excel – Power BI). |
| **Tuần 6** | Phase 18 – 20 | Final Report, Executive Summary, GitHub Portfolio (`README.md`), CV & Luyện phỏng vấn. |

---

## 3. Project Tracker (Theo dõi chi tiết)

| Task ID | Phase | Task Name | Dependency | Priority | Est. Duration | Status | Deliverable | Acceptance Criteria |
|---|---|---|---|---|---|---|---|---|
| T-01 | Phase 01 | Khởi tạo Project Charter, Plan, Decision Log | None | Must Have | 0.5 ngày | In Progress | `project_charter.md`, `project_plan.md`, `decision_log.md` | Đủ 7 Stakeholders, rõ In/Out-of-scope |
| T-02 | Phase 02 | Phân tích yêu cầu & Business Question Matrix | T-01 | Must Have | 1 ngày | Not Started | `business_requirements.md`, `stakeholder_requirements.md` | Phân loại rõ Descriptive/Diagnostic/Prescriptive |
| T-03 | Phase 03 | Cài đặt Python `.venv`, MySQL 8.x, Power BI, Git | T-01 | Must Have | 0.5 ngày | Not Started | `.env.example`, `.gitignore`, `requirements.txt` | Kết nối thành công Python $\leftrightarrow$ MySQL |
| T-04 | Phase 04 | Tải Olist Dataset & lập Data Inventory | T-03 | Must Have | 0.5 ngày | Not Started | 9 file CSV trong `data/raw/`, `data/README.md` | Đủ 9 file, nguyên vẹn bản gốc |
| T-05 | Phase 05 | Data Profiling & xây dựng Data Dictionary, ERD sơ bộ | T-04 | Must Have | 2 ngày | Not Started | `01_data_understanding.ipynb`, `02_data_profiling.ipynb`, `data_dictionary.md` | Kiểm tra đủ PK/FK, grain, cardinality thực tế |
| T-06 | Phase 06 | Làm sạch dữ liệu & ghi Cleaning Log | T-05 | Must Have | 2 ngày | Not Started | `03_data_cleaning.ipynb`, `data_cleaning_rules.md` | Không xóa NULL/Outlier máy móc, có log trước/sau |
| T-07 | Phase 07 | Feature Engineering (Sales, Logistics, Customer, Review) | T-06 | Must Have | 1.5 ngày | Not Started | `04_data_transformation.ipynb` | Rõ công thức, xử lý đúng mốc 00:00 khi tính giao trễ |
| T-08 | Phase 08 | Data Validation & Data Quality Report | T-07 | Must Have | 1 ngày | Not Started | `05_data_validation.ipynb`, `data_quality_report.md` | Đối chiếu tổng tiền & số dòng PASS/WARNING/FAIL |
| T-09 | Phase 09 | Thiết kế MySQL Schema & ETL Pipeline (`src/`) | T-08 | Must Have | 2 ngày | Not Started | `sql/01..06`, `src/*.py` | Pipeline chạy lại không trùng lặp, có PK/FK/Index |
| T-10 | Phase 10 | Phân tích $\ge$ 40 câu hỏi SQL nghiệp vụ | T-09 | Must Have | 3 ngày | Not Started | `sql/07..16` | Đủ 8 nhóm phân tích, giải thích grain & output thực tế |
| T-11 | Phase 11 | Exploratory Data Analysis (Python) | T-08 | Must Have | 2 ngày | Not Started | `06_exploratory_data_analysis.ipynb`, `08_statistical_analysis.ipynb` | Biểu đồ chuẩn, có nhận xét & ý nghĩa kinh doanh |
| T-12 | Phase 12 | Customer Segmentation (RFM & Cohort Analysis) | T-10, T-11 | Must Have | 2 ngày | Not Started | `07_customer_rfm_analysis.ipynb`, `sql/14_rfm_analysis.sql` | Dùng `customer_unique_id`, khớp kết quả SQL vs Python |
| T-13 | Phase 13 | Thiết kế Star Schema cho Power BI | T-09 | Must Have | 1 ngày | Not Started | `powerbi/data_model.md` | Không Fan-out, kiểm soát Filter Direction |
| T-14 | Phase 14 | Xây dựng KPI Dictionary & DAX Measures | T-13 | Must Have | 2 ngày | Not Started | `docs/kpi_dictionary.md`, `powerbi/dax_measures.md` | Định nghĩa rõ tử số/mẫu số, tránh chia cho 0 |
| T-15 | Phase 15 | Phát triển 4 trang Power BI Dashboard (MVP) | T-14 | Must Have | 3 ngày | Not Started | `powerbi/ecommerce_dashboard.pbix`, `dashboard_design.md` | Đạt chuẩn UI/UX 16:9, tương tác mượt |
| T-16 | Phase 16 | Viết Business Insights & Recommendations | T-15 | Must Have | 1.5 ngày | Not Started | `reports/business_insights.md`, `recommendations.md` | Mọi insight có bằng chứng & Action Plan |
| T-17 | Phase 17 | Testing & KPI Reconciliation (4 công cụ) | T-15 | Must Have | 1.5 ngày | Not Started | `excel/kpi_reconciliation.xlsx` | Khớp số liệu Python – MySQL – Excel – Power BI |
| T-18 | Phase 18 | Hoàn thiện tài liệu & Final Project Report | T-16, T-17 | Must Have | 1.5 ngày | Not Started | `reports/executive_summary.md`, `final_project_report.md` | Đầy đủ, mạch lạc, rõ hạn chế dự án |
| T-19 | Phase 19 | Đóng gói GitHub Portfolio & README chuyên nghiệp | T-18 | Must Have | 1 ngày | Not Started | `README.md`, `images/` | Không lộ mật khẩu, tái lập được dự án |
| T-20 | Phase 20 | Viết CV & Luyện phỏng vấn Data Analyst | T-19 | Must Have | 1 ngày | Not Started | CV bullets (VI/EN), Q&A prep | Trả lời trôi chảy, đúng chuẩn Intern/Junior |
| T-21 | Phase 15+ | Mở rộng Page 05 (Seller) & Page 06 (Payment) | T-15 | Should Have | 1.5 ngày | Not Started | Cập nhật `.pbix` | Bổ sung sau khi hoàn thành MVP |
