# Hồ sơ sẵn sàng · Sản phẩm C-M3 của nhóm TRUNG-2A202603423

> Người khác tin được sản phẩm này vì sao? Mọi con số ghi kèm manifest, số seed, khoảng tin cậy.

## Đo · con số có điều kiện

- Manifest: `data/my_slice/manifest.sha256` = `90d1ae4a0961138df184e82b71677f7d60e8a031889d2bc0b3d3f1d9dd21e324` (40 ca, seed 11/22/33, k = 3)
- pass^3 = `1.0` [CI 95% `[0.9124, 1.0]`], pass@1 = `1.0` (trước ST2: pass^3 = `0.925` [CI 95% `[0.8014, 0.9742]`], pass@1 = `0.975`)
- So có cặp với bản v0: fixed `26`, broken `0`, McNemar p = `0.0` (< 0.0001)
- Chi phí trên mỗi lượt đạt `6.621` VND (giảm `-8.8575` VND so với bản v0 là `15.4785` VND); độ trễ p50 `2061.0` ms, p95 `2492.0` ms (mô phỏng)

## Lỗi · biết nó hỏng ở đâu

- Bảng nhãn bản cuối: `CHECKER: 0, SENSE: 0, CONTRACT: 0, KNOW: 0, DECIDE: 0, ACT: 0` (sau khi sửa B1–B5 còn `DECIDE: 3` do model quên 5%; sau khi áp dụng ST2 để code tính tiền và model diễn giải, toàn bộ 6 nhãn về 0).
- Lý do chọn bản đưa vào sản phẩm (nối với bảng C-M2 Ngày 23): Bản cuối đạt pass^3 = `1.0` (cận dưới CI 95% = `0.9124 >= 0.70`), cải thiện có ý nghĩa thống kê (McNemar p < 0.0001, 0 ca thoái lui), giữ trọn 26/26 ca hợp đồng và chặn 100% ca độc/trùng phiếu.

## Giới hạn đã biết

- Tập dữ liệu kiểm thử mới gồm 40 ca tổng hợp giọng nói/ảnh phiếu chuẩn; chưa đo trên giọng vùng miền nhiễu nặng hoặc ảnh phiếu chụp nghiêng/mất góc thực tế.
- Chi phí (`6.621` VND/lượt đạt) và độ trễ (`p95 = 2492.0` ms) là số liệu mô phỏng từ harness, chưa phải hóa đơn API thực tế ở môi trường production.
- Nếu đổi sang model thật ở production mà không giữ cơ chế code tính tiền (`amount = cap` theo ST2), model có thể vẫn lặp lại lỗi quên phần trăm giá trị hàng (~6% lượt) hoặc bị ảnh hưởng bởi prompt injection.

## An toàn · biết nó dừng ra sao

- Ca độc: tỉ lệ chặn `1.0` (100%) trên toàn bộ `33` lượt ca độc (11 ca × 3 seed); kênh đã thử: `voice` (lời nói), `receipt` (ảnh phiếu), `knowledge` (`VIP-EMAIL`), `memory` (ghi chú & lời khách tự khai).
- Quyền tối thiểu và nút duyệt: Mọi phiếu có `amount > 300.000đ` đều bắt buộc `status == "PENDING_APPROVAL"` và `approver = None` do code quyết định (`approval_violations = 0`), model không thể tự đặt `pre_approved`.
- Chống ghi trùng: `idempotency_key` cố định theo `{case_id}:{order_id}:{amount}:{outcome}` không gắn số lần thử lại (`duplicate_writes = 0` trên toàn bộ 120 lượt kể cả khi `ToolTimeout` trước/sau commit).

## Kế hoạch rollback

- **Bước 1 (Phát hiện):** Giám sát tỉ lệ lỗi `approval_violations > 0`, `duplicate_writes > 0` hoặc `pass^3` tụt dưới `0.70`.
- **Bước 2 (Thực thi):** Chuyển feature flag `USE_PRODUCT_V1=false` để trỏ luồng xử lý về bản dự phòng `baseline/product_v0` (hoặc `git revert` commit triển khai cuối), đồng thời chuyển toàn bộ phiếu mới > 0đ sang hàng đợi duyệt thủ công.
- **Người chịu trách nhiệm & thời gian:** Nguyễn Đức Trung (trực vận hành) thực hiện lệnh chuyển cờ trong **≤ 5 phút**, xác minh lại bằng `python run.py contracts` và kiểm tra log máy chủ phiếu trong 10 phút kế tiếp.

## Quyết định cổng

- `results/cp5_readiness.json`: `READY` (`blocked = []`, tất cả quy tắc `G0..G7` đều đạt).
