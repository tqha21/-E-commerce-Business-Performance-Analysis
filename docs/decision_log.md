# DECISION LOG

Tài liệu này ghi nhận toàn bộ các quyết định quan trọng về kỹ thuật, kiến trúc và quy tắc nghiệp vụ trong suốt dự án nhằm đảm bảo tính nhất quán và khả năng giải trình khi phỏng vấn.

| Decision ID | Date | Phase | Topic | Decision | Rationale (Lý do) | Impact |
|---|---|---|---|---|---|---|
| **DEC-001** | 2026-12-02 | Phase 01 | Tech Stack | Sử dụng Python (Pandas/SQLAlchemy) + MySQL 8.x + Power BI Desktop + Excel (đối chiếu chéo). | Bộ dữ liệu có ~100k đơn hàng phân tách thành 9 bảng quan hệ; dùng MySQL giúp quản lý khóa ngoại, tránh Fan-out và thực hành SQL chuyên sâu đúng chuẩn doanh nghiệp. | Toàn bộ Pipeline ETL và Analytics Layer. |
| **DEC-002** | 2026-12-02 | Phase 01 | Scope Strategy | Áp dụng chiến lược **MVP First**: hoàn thiện 4 trang Dashboard cốt lõi trước khi mở rộng Page 05–06. | Tránh tình trạng dàn trải quá nhiều biểu đồ nhưng thiếu chiều sâu kiểm chứng số liệu và Insights. | Đảm bảo tiến độ 4–6 tuần và chất lượng Portfolio. |
| **DEC-003** | 2026-12-02 | Phase 01 | Financial Metrics | **Không tính** Profit, Profit Margin, ROI, ROAS, CAC; chỉ tính GMV, Freight Value và Payment Value tách biệt. | Dataset Olist không cung cấp giá vốn hàng bán (COGS) và chi phí marketing/vận hành; việc tự giả định chi phí sẽ vi phạm tính trung thực dữ liệu. | Ảnh hưởng trực tiếp đến KPI Dictionary và cách trả lời Stakeholder/Phỏng vấn. |
