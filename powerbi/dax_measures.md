# DAX MEASURES

Toàn bộ Measures được đặt trong một bảng chuyên biệt `_Measures` để dễ quản lý và đồng bộ với `docs/kpi_dictionary.md`.

```dax
// ============================================================================
// 1. SALES & ORDER MEASURES
// ============================================================================
Total Orders = DISTINCTCOUNT(FactOrders[order_id])

Delivered Orders =
CALCULATE(
    [Total Orders],
    FactOrders[order_status] = "delivered"
)

Total GMV =
CALCULATE(
    SUM(FactOrderItems[price]),
    FactOrders[order_status] = "delivered"
)

Total Freight =
CALCULATE(
    SUM(FactOrderItems[freight_value]),
    FactOrders[order_status] = "delivered"
)

Total Items Sold =
CALCULATE(
    COUNTROWS(FactOrderItems),
    FactOrders[order_status] = "delivered"
)

AOV (Delivered) =
DIVIDE([Total GMV], [Delivered Orders])

Previous Month GMV =
CALCULATE(
    [Total GMV],
    DATEADD(DimDate[Date], -1, MONTH)
)

MoM GMV Growth % =
VAR PrevGMV = [Previous Month GMV]
RETURN
IF(
    NOT ISBLANK(PrevGMV),
    DIVIDE([Total GMV] - PrevGMV, PrevGMV)
)

Cumulative GMV =
CALCULATE(
    [Total GMV],
    FILTER(
        ALLSELECTED(DimDate[Date]),
        DimDate[Date] <= MAX(DimDate[Date])
    )
)

// ============================================================================
// 2. CUSTOMER MEASURES
// ============================================================================
Unique Customers =
CALCULATE(
    DISTINCTCOUNT(DimCustomers[customer_unique_id]),
    FactOrders[order_status] = "delivered"
)

Repeat Customers =
VAR CustomerOrderCounts =
    SUMMARIZE(
        FILTER(FactOrders, FactOrders[order_status] = "delivered"),
        DimCustomers[customer_unique_id],
        "OrderCount", DISTINCTCOUNT(FactOrders[order_id])
    )
RETURN
COUNTROWS(
    FILTER(CustomerOrderCounts, [OrderCount] >= 2)
)

Repeat Purchase Rate % =
DIVIDE([Repeat Customers], [Unique Customers])

// ============================================================================
// 3. LOGISTICS & SATISFACTION MEASURES
// ============================================================================
Valid Delivery Orders =
CALCULATE(
    [Delivered Orders],
    NOT ISBLANK(FactOrders[is_late_delivery])
)

Late Orders =
CALCULATE(
    [Delivered Orders],
    FactOrders[is_late_delivery] = 1
)

Late Delivery Rate % =
DIVIDE([Late Orders], [Valid Delivery Orders])

On-time Delivery Rate % =
IF(
    NOT ISBLANK([Late Delivery Rate %]),
    1 - [Late Delivery Rate %]
)

Average Delivery Days =
CALCULATE(
    AVERAGE(FactOrders[delivery_days]),
    FactOrders[order_status] = "delivered",
    NOT ISBLANK(FactOrders[delivery_days])
)

Cancellation Rate % =
VAR CanceledOrders =
    CALCULATE([Total Orders], FactOrders[order_status] = "canceled")
RETURN
DIVIDE(CanceledOrders, [Total Orders])

Freight to GMV Ratio % =
DIVIDE([Total Freight], [Total GMV])

Average Review Score =
AVERAGE(FactReviews[review_score])

Negative Review Rate % =
VAR NegReviews =
    CALCULATE(
        COUNTROWS(FactReviews),
        FactReviews[review_score] IN {1, 2}
    )
RETURN
DIVIDE(NegReviews, COUNTROWS(FactReviews))
```
