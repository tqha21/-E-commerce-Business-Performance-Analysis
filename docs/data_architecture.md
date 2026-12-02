# DATA ARCHITECTURE

## 1. Kiến trúc luồng dữ liệu End-to-End

```mermaid
flowchart LR
    A["1. Raw Layer<br/>(data/raw/*.csv - Read Only)"] --> B["2. Python ETL: Extract & Clean<br/>(src/extract.py, src/clean.py)"]
    B --> C["3. Cleaned & Rejected Layer<br/>(data/cleaned/, data/rejected/)"]
    B --> D["4. Python Transform & Validate<br/>(src/transform.py, src/validate.py)"]
    D --> E["5. Processed Layer<br/>(data/processed/)"]
    E --> F["6. MySQL Staging Layer<br/>(stg_* tables)"]
    F --> G["7. MySQL Core Layer<br/>(3NF Tables, PK/FK, Indexes)"]
    G --> H["8. Analytics Layer<br/>(vw_* Analytical Views)"]
    H --> I["9. Power BI Semantic Model<br/>(Star Schema & DAX Measures)"]
    I --> J["10. Presentation Layer<br/>(4 Core Pages + Insights)"]
    E -.->|"Cross-check"| K["Excel Reconciliation<br/>(excel/kpi_reconciliation.xlsx)"]
    G -.->|"Cross-check"| K
    I -.->|"Cross-check"| K
```

## 2. Vai trò từng tầng dữ liệu

| Tầng | Vị trí lưu trữ | Mục đích | Quy tắc bảo toàn |
|---|---|---|---|
| **Raw Layer** | `data/raw/` | Lưu nguyên bản 9 file CSV từ Kaggle Olist. | Tuyệt đối chỉ đọc (*Read-only*), không chỉnh sửa thủ công, không push lên Git. |
| **Cleaned Layer** | `data/cleaned/` & `data/rejected/` | Dữ liệu đã chuẩn hóa kiểu dữ liệu, text, mã bưu chính; tách dòng lỗi sang `rejected/`. | Mọi thao tác đều ghi vào `CleaningLog` (số dòng trước/sau, lý do). |
| **Processed Layer** | `data/processed/` | Dữ liệu đã tạo các đặc trưng phân tích (Logistics durations, Late flag, RFM base). | Đảm bảo tính nhất quán công thức với SQL và DAX. |
| **MySQL Staging** | `stg_*` trong `ecommerce_analytics` | Tiếp nhận dữ liệu từ Python bằng batch insert, kiểm tra số dòng trước khi vào Core. | Có thể `TRUNCATE` và nạp lại khi chạy pipeline. |
| **MySQL Core** | Bảng chuẩn hóa trong `ecommerce_analytics` | Lưu trữ quan hệ 3NF với `PRIMARY KEY`, `FOREIGN KEY`, `CHECK`, `INDEX`. | Không dùng `if_exists='replace'` làm mất cấu trúc bảng. |
| **Analytics Layer** | `vw_*` Views trong MySQL | Chuẩn hóa logic tính GMV, Logistics, Customer KPI phục vụ Power BI & SQL Analysis. | Kiểm soát chặt Data Grain để tránh Fan-out. |
| **Presentation Layer** | `powerbi/ecommerce_dashboard.pbix` | Mô hình Star Schema, DAX Measures và Dashboard 16:9 tương tác. | Đối chiếu khớp 100% với Python, MySQL và Excel. |
