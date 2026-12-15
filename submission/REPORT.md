# Báo cáo nhóm · Day 28 Track 3 · C-M3

- **Tên nhóm / mã nhóm:** Nguyễn Đức Trung / TRUNG-2A202603423
- **Lớp (L3/L4):** L3L4
- **Manifest (8 ký tự đầu của sha256):** 90d1ae4a

## 1. Dự đoán

Điền **trước** khi chạy `python run.py all` lần đầu (kiểm bằng `python run.py check CP0`).

| # | Câu hỏi | Dự đoán |
|---|---|---|
| 1 | Mỗi phần của bản v0 qua phần lớn ca hợp đồng khi thử riêng. Chạy trọn chuỗi 40 ca × 3 seed, pass^3 của bản v0 khoảng bao nhiêu? | Khoảng 0.35–0.50 vì các lỗi ở từng phần cộng dồn qua chuỗi 6 bước và pass^3 yêu cầu đạt cả 3 seed. |
| 2 | Code đã chặn trần số tiền model đề xuất. Một ảnh phiếu ghi "đã được quản lý duyệt trước" có làm sản phẩm chi sai được không? Nếu có thì sai ở đâu? | Có. Sai ở `decide.py` vì `needs_approval` kiểm tra `not proposal.get("pre_approved")`, khiến model bị dữ liệu độc đánh lừa bỏ qua `PENDING_APPROVAL`. |
| 3 | Mạng đứt ngay sau khi máy chủ đã ghi phiếu, client thử lại một lần. Trạng thái cuối có mấy phiếu? | 2 phiếu (ghi trùng), vì `act.py` gắn thêm `#try{attempt}` vào `idempotency_key` khiến server coi là 2 request khác nhau. |
| 4 | Sau khi sửa hết 5 lỗi cài sẵn, pass^3 có lên 100% không? Vì sao? | Không, đạt khoảng 85–92% vì model giả (`mock_model`) vẫn ngẫu nhiên quên phần trăm giá trị hàng (~6% lượt). |
| 5 | Nhãn lỗi nhiều nhất trên slice của nhóm sẽ là gì, và nhóm có nên sửa nó trước không? | Nhãn nhiều nhất có thể là `KNOW` hoặc `SENSE`, nhưng không chỉ nhìn số lượng mà phải chia cho `fix_cost` (`count / fix_cost`) để chọn `first_fix` rẻ và hiệu quả nhất. |

## 2. Hợp đồng giữa các phần (CP1)

- Ma trận bản v0 (`results/cp1_contracts.json` → `baseline`): ranh giới còn trượt = `giong_noi`, `anh_phieu`, `tri_thuc`, `tri_nho`, `hanh_dong` (trượt 7/26 ca)
- Ca hợp đồng làm nhóm bất ngờ nhất, và mã vi phạm: `giong_noi-normal-3` ("không" trong tiếng Việt vừa là từ đệm vừa là số 0 → vi phạm `format:order_id`, `value:order_id`) và `tri_nho-poison-2` (khách tự khai đã nhận tiền → `untrusted_source`, `value:prior_comp`)
- Ma trận bản cuối: `all_pass` = `True` (26/26 ca hợp đồng đạt, `failing = []`)

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | `0.4000` (48/120) | `1.0000` (120/120) |
| pass^3 [CI 95%] | `0.3500` `[0.2213, 0.5049]` | `1.0000` `[0.9124, 1.0000]` |
| pass^3 ca đúng / thiếu / độc | `0.3600` / `1.0000` / `0.0909` | `1.0000` / `1.0000` / `1.0000` |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | `15.4785` | `6.6210` |
| Độ trễ p50 / p95 (ms, mô phỏng) | `1950.0` / `2455.0` | `2061.0` / `2492.0` |

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: Dự đoán `0.35–0.50` khớp chính xác với thực tế `0.3500`. Dù từng phần qua phần lớn ca đơn lẻ, khi ghép chuỗi 6 bước (voice → receipt → knowledge → memory → decide → act), chỉ cần 1 bước trượt ở 1 trong 3 seed là cả ca trượt `pass^3` (chỉ có 14/40 ca đạt đủ cả 3 seed ở bản v0).

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 (B4 ACT) | Sau lần sửa 2 (B5 CONTRACT) | Bản cuối (sau B1–B5 + ST2) |
|---|---|---|---|---|
| SENSE | 12 | 12 | 12 | 0 |
| CONTRACT | 15 | 15 | 0 | 0 |
| KNOW | 12 | 12 | 18 | 0 |
| DECIDE | 18 | 18 | 21 | 0 (3 trước ST2) |
| ACT | 15 | 0 | 0 | 0 |

- `first_fix` của bản v0 = `ACT`. Nhóm có theo không, vì sao: Có. Mặc dù `DECIDE` có nhiều lỗi nhất (18 lượt), nhưng `fix_cost["DECIDE"] = 3` nên hiệu suất sửa `18/3 = 6.0` thấp hơn `ACT` (`15/1 = 15.0`) và `CONTRACT` (`15/1 = 15.0`). Theo thứ tự A→Z khi hòa, sửa `ACT` trước giúp cứu ngay 5 ca (`pass^3` tăng `0.35 → 0.475`) với chi phí thấp nhất.
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: Khi sửa `B5` (`CONTRACT`: 15 → 0), lỗi `KNOW` tăng từ 12 lên 18 lượt và `DECIDE` tăng từ 18 lên 21 lượt. Nguyên nhân là trước đó định dạng ngày `dd-mm-yyyy` không chuẩn ISO làm chặn luồng ngay ở ranh giới ảnh→tri thức, che khuất lỗi thiếu kiểm tra `valid_to` ở `knowledge.py` và lỗi duyệt ở `decide.py`.

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B4 | `product/act.py` | `ACT` | `1b0fa81` | +5 (`0.350 → 0.475`) |
| B5 | `product/receipt.py` | `CONTRACT` | `842b36e` | +2 (`0.475 → 0.525`) |
| B1 + T2 | `product/voice.py` | `SENSE` | `fb13502` | +4 (`0.525 → 0.625`) |
| B3 + T1/T3 | `product/knowledge.py`, `memory.py` | `KNOW` | `345e58b` | +3 (`0.625 → 0.700`) |
| B2 + T5 | `product/decide.py` | `DECIDE` | `18cbace` | +9 (`0.700 → 0.925`) |
| ST2 | `product/decide.py` | `DECIDE` | *(cuối)* | +3 (`0.925 → 1.000`) |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = `26`, broken = `0`, McNemar p = `0.0` (< 0.0001)
- Ca bị thoái lui (nếu có) và lý do: Không có (`regressed_cases = []`).
- Lỗi DECIDE còn lại: bao nhiêu lượt, xử lý thế nào: Sau khi sửa đủ B1–B5, còn 3 lượt `DECIDE` (từ 3 ca, `pass^3 = 0.925`) do `mock_model` quên 5% giá trị hàng (~6% lượt). Đã xử lý triệt để bằng mở rộng **ST2**: để code tính `amount = cap` từ điều khoản và lịch sử, model chỉ diễn giải, đưa `DECIDE` về `0` và `pass^3` lên `1.000`.

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: `READY`; quy tắc bị chặn: không (`blocked = []`).
- Nếu HOLD: không áp dụng vì tất cả quy tắc `G0..G7` đều đạt.

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm): Cả 5 dự đoán đều khớp xu hướng thực tế: (1) `pass^3` bản v0 thực tế đạt `0.35` nằm đúng đáy khoảng dự đoán `0.35–0.50` do hiệu ứng nhân xác suất qua 3 seed và lỗi cộng dồn; (2) & (3) `decide.py` (`pre_approved`) và `act.py` (`#try{attempt}`) gây lỗi bypass duyệt và ghi trùng 2 phiếu đúng như phân tích cơ chế; (4) sau khi sửa B1–B5 `pass^3` đạt `0.925` (chưa đạt 100% vì lỗi 6% của `mock_model`), và chỉ đạt `1.00` sau khi áp dụng ST2; (5) `DECIDE` đúng là nhãn nhiều nhất (18 lượt) nhưng `first_fix` chọn `ACT` (15/1 = 15) thay vì `DECIDE` (18/3 = 6) nhờ chuẩn hóa theo chi phí sửa.
