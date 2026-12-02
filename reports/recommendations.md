# BUSINESS RECOMMENDATIONS & ACTION PLAN

Bảng kế hoạch hành động gắn với từng Stakeholder và KPI giám sát:

| Action ID | Problem | Recommended Action | Evidence Source | Priority | Effort | Owner | Monitoring KPI |
|---|---|---|---|---|---|---|---|
| **ACT-01** | Đơn giao trễ làm giảm điểm đánh giá 1–2 sao | Thiết lập cảnh báo sớm SLA bàn giao đơn (`> 48h` từ lúc `approved`) và rà soát đối tác vận chuyển tại các bang trễ cao | `sql/12`, `sql/13`, `nb/08` | High | Medium | Logistics & Operations Manager | `Late Delivery Rate %`, `Negative Review Rate %` |
| **ACT-02** | Tỷ lệ mua lại (Repeat Purchase) thấp | Chạy chiến dịch tái tiếp thị (voucher đơn thứ 2) cho nhóm *New/Recent* và chăm sóc VIP cho *Champions* | `sql/09`, `sql/14`, `nb/07` | High | Medium | Marketing Manager | `Repeat Purchase Rate %`, `Cohort Retention Rate %` |
| **ACT-03** | Rủi ro tập trung Seller & Seller giao trễ | Đánh giá định kỳ nhóm Seller Top GMV nhưng có `Late Rate` vượt ngưỡng; hỗ trợ quy trình đóng gói/bàn giao | `sql/10`, `sql/15` | Medium | Low | Marketplace Manager | `Seller Late Rate %`, `Seller GMV Share %` |
| **ACT-04** | Phí vận chuyển cao ở một số khu vực xa | Thử nghiệm ngưỡng freeship theo AOV cho danh mục nhóm A tại các bang có `Freight-to-GMV` cao | `sql/08`, `sql/12` | Medium | High | Sales & Logistics Manager | `Freight-to-GMV Ratio %`, `AOV` |
