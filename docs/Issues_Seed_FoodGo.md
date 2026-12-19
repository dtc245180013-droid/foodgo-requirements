# Bộ Issues mẫu cho FoodGo (Bài 1 — Mục 5.8)

Tổng cộng: **2 NEED + 4 FEAT + 5 UC + 3 SUPL = 14 Issues** (đạt yêu cầu >= 12 issues).

## 1. NEED (2 Epic Issues)
1. **[NEED-01] Đặt món và thanh toán nhanh chóng** (`feature`, `NEED-01`, `P0-Critical`)
   - Mục tiêu: Giúp khách hàng tìm quán, đặt món và thanh toán trong < 2 phút.
2. **[NEED-02] Theo dõi giao hàng thời gian thực** (`feature`, `NEED-02`, `P1-High`)
   - Mục tiêu: Giảm 50% cuộc gọi hỏi đơn hàng nhờ bản đồ theo dõi tài xế trực tiếp.

## 2. FEAT (4 Feature Issues)
1. **[FEAT-01] Tìm kiếm & Đặt món ăn** (`feature`, `NEED-01`, `P0-Critical`)
   - Task List: `- [ ] #7 UC-ORD-01`, `- [ ] #8 UC-ORD-02`
2. **[FEAT-02] Thanh toán đa kênh (Ví điện tử / Thẻ / COD)** (`feature`, `NEED-01`, `P0-Critical`)
   - Task List: `- [ ] #9 UC-PAY-01`
3. **[FEAT-03] Theo dõi vị trí tài xế Real-time** (`feature`, `NEED-02`, `P1-High`)
   - Task List: `- [ ] #10 UC-TRK-01`
4. **[FEAT-04] Đánh giá & Phản hồi đơn hàng** (`feature`, `NEED-02`, `P2-Medium`)
   - Task List: `- [ ] #11 UC-REV-01`

## 3. UC (5 Use Case Issues)
1. **[UC-ORD-01] Khách hàng tìm kiếm món ăn theo vị trí & từ khóa** (`use-case`, `NEED-01`, `P0-Critical`) — `FEAT ID: FEAT-01`
2. **[UC-ORD-02] Khách hàng thêm món vào giỏ và đặt hàng** (`use-case`, `NEED-01`, `P0-Critical`) — `FEAT ID: FEAT-01`
3. **[UC-PAY-01] Khách hàng thanh toán qua MoMo/VNPay** (`use-case`, `NEED-01`, `P0-Critical`) — `FEAT ID: FEAT-02`
4. **[UC-TRK-01] Khách hàng xem vị trí tài xế trên bản đồ GPS** (`use-case`, `NEED-02`, `P1-High`) — `FEAT ID: FEAT-03`
5. **[UC-REV-01] Khách hàng đánh giá 1-5 sao cho quán và tài xế** (`use-case`, `NEED-02`, `P2-Medium`) — `FEAT ID: FEAT-04`

## 4. SUPL (3 Non-functional Issues)
1. **[SUPL-P-01] Thời gian phản hồi tìm kiếm quán < 1.5s** (`non-functional`, `FURPS-P`, `NEED-01`, `P0-Critical`) — Liên kết: `FEAT-01`, `UC-ORD-01`
2. **[SUPL-R-01] Độ trễ cập nhật GPS tài xế <= 5 giây** (`non-functional`, `FURPS-R`, `NEED-02`, `P1-High`) — Liên kết: `FEAT-03`, `UC-TRK-01`
3. **[SUPL-S-01] Tuân thủ bảo mật thanh toán PCI-DSS** (`non-functional`, `FURPS-S`, `NEED-01`, `P0-Critical`) — Liên kết: `FEAT-02`, `UC-PAY-01`
