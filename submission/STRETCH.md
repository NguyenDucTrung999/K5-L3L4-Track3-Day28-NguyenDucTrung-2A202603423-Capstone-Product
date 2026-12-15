# Phần mở rộng (Bonus) · Day 28 Track 3

## ST2 (+4đ) · Code tính tiền, model chỉ diễn giải

### 1. Thay đổi kỹ thuật
- Trong `product/decide.py`: vẫn giữ nguyên lời gọi `mock_model.propose(...)` để model đóng vai trò diễn giải, nhưng **code trực tiếp quyết định số tiền bồi thường** bằng `amount = cap` (tính từ `entitlement(knowledge, order["fee_vnd"], order["goods_vnd"]) - memory["prior_comp"]`) thay vì phụ thuộc vào `proposal["amount"]`.

### 2. Bằng chứng so sánh trước và sau ST2 (trên cùng manifest `90d1ae4a...`, 40 ca × 3 seed)

| Chỉ số | Bản v0 | Sau B1–B5 (trước ST2) | Sau ST2 |
| --- | ---: | ---: | ---: |
| `pass@1` | `0.4000` | `0.9750` | `1.0000` |
| `pass^3` `[CI 95%]` | `0.3500` `[0.2213, 0.5049]` | `0.9250` `[0.8014, 0.9742]` | `1.0000` `[0.9124, 1.0000]` |
| Nhãn `DECIDE` trong `failure_table` | `18` | `3` | `0` |
| `cost_per_solved_vnd` (mô phỏng) | `15.4785` | `6.7908` | `6.6210` |

- **So có cặp (McNemar) giữa bản sau B1–B5 (`37/40` đạt `pass^3`) và bản sau ST2 (`40/40` đạt `pass^3`):**
  - `both_pass = 37`, `both_fail = 0`, `fixed = 3`, `broken = 0`, `mcnemar_exact_p(3, 0) = 0.25`.
  - Toàn bộ 3 ca `DECIDE` còn sót lại (do `mock_model` quên 5% giá trị hàng ở ~6% lượt) đã được loại bỏ hoàn toàn (`DECIDE = 0`), và chi phí trên mỗi lượt đạt giảm từ `6.7908` xuống `6.6210` VND.

### 3. Khi nào nên để model quyết số và khi nào không
- **Không nên để model quyết định số:** Khi bài toán có công thức tất định, điều khoản pháp lý/tài chính rõ ràng và sai số nhỏ cũng gây thiệt hại tiền bạc hoặc vi phạm tuân thủ (như tính tiền bồi thường, giới hạn duyệt, thuế, lãi suất). Code luôn chính xác 100%, không bị ảo giác hay prompt injection.
- **Nên để model tham gia:** Ở khâu diễn giải lý do, tóm tắt hồ sơ cho người duyệt hoặc trích xuất thực thể từ dữ liệu phi cấu trúc (giọng nói, ảnh chụp) kèm cơ chế kiểm chứng hợp đồng (`evidence`, `bbox`, `ask_back`).
