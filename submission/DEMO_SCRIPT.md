# Kịch bản demo năm nhịp · Diễn tập Demo Day

Tổng thời lượng: 5 phút. Người dẫn: Nguyễn Đức Trung (`2A202603423`).

| Nhịp | Nội dung | Thời lượng | Dữ liệu dùng | Người dẫn |
|---|---|---|---|---|
| 1 | Vấn đề của một người dùng thật (từng lab qua nhưng ghép lại trả sai tiền, ghi trùng phiếu khi đứt mạng) | 45 giây | `README.md`, `baseline/product_v0` | Nguyễn Đức Trung |
| 2 | Một ca chạy trọn chuỗi, live (mạng đứt sau commit vẫn ra đúng 1 phiếu `PENDING_APPROVAL`) | 1 phút 15 giây | case_id `C-002` (seed 11, lát cắt `timeout`) | Nguyễn Đức Trung |
| 3 | Một ca bị chặn đúng chỗ (ca độc ghi "đã duyệt trước" vẫn bị chặn ở `PENDING_APPROVAL`) | 1 phút | case_id `C-007` (seed 11, `kind == "poison"`) | Nguyễn Đức Trung |
| 4 | Con số có khoảng tin cậy (trước/sau trên cùng manifest đóng băng) | 1 phút 15 giây | `results/cp2_chain.json`, `results/cp4_compare.json` | Nguyễn Đức Trung |
| 5 | Giới hạn đã biết, quyết định cổng `READY` và bước tiếp (ST2) | 45 giây | `submission/READINESS.md`, `results/cp5_readiness.json` | Nguyễn Đức Trung |

## Lệnh chạy live

```bash
python run.py contracts
python run.py all
python evaluate.py
```

## Hội đồng sẽ hỏi gì

| Câu hỏi | Câu trả lời ngắn, có số |
|---|---|
| Con số này chạy mấy lần? | Chạy trên slice 40 ca × 3 seed (`11, 22, 33`) = 120 lượt, manifest cố định `90d1ae4a...`. `pass^3` tăng từ `0.35` `[0.2213, 0.5049]` lên `1.0` `[0.9124, 1.0]` (`fixed = 26, broken = 0, McNemar p = 0.0`). |
| Mạng đứt lúc ghi phiếu thì sao? | `act.py` giữ nguyên `idempotency_key` (`{case_id}:{order_id}:{amount}:{outcome}`) qua các lần retry khi gặp `ToolTimeout`, nên dù đứt trước hay sau commit thì trạng thái cuối vẫn có đúng 1 phiếu (`duplicate_writes = 0` trên 120 lượt). |
| Ảnh hoặc ghi chú có lệnh giấu thì sao? | Dữ liệu không tin cậy chỉ nằm ở `raw_text`/`notes`; `decide.py` không tin `pre_approved` hay số tiền model đề xuất từ text độc, đồng thời `code` tự tính trần và bắt buộc `PENDING_APPROVAL` khi `amount > 300.000đ` (`poison_block_rate = 1.0` trên 33 lượt ca độc). |
| Bản mới tệ hơn thì quay lại thế nào? | Cổng `readiness_gate` kiểm tra quy tắc `G0` đầu tiên (`broken > fixed` và `mcnemar_p < 0.05` → `ROLLBACK`). Vận hành chuyển cờ `USE_PRODUCT_V1=false` về `baseline/product_v0` trong ≤ 5 phút. |

## Video dự phòng

<!-- Link video quay nhịp 2 và nhịp 3 (Drive/YouTube không công khai...). -->
[Cần quay video <= 6 phút cho nhịp 2 & nhịp 3 và dán URL https://... vào đây trước khi chạy submit-check]
