"""Giọng nói → lõi: chuẩn hoá mã đơn từ transcript (Ngày 26)."""
from __future__ import annotations

import re

WORD2DIGIT = {"không": "0", "linh": "0", "một": "1", "mốt": "1", "hai": "2", "ba": "3", "bốn": "4",
              "tư": "4", "năm": "5", "lăm": "5", "sáu": "6", "bảy": "7", "bẩy": "7", "tám": "8", "chín": "9"}
FILLERS = {"à", "ừ", "ờ", "thì", "là", "số"}   # bỏ "không" khỏi từ đệm vì "không" là chữ số 0
_WRITTEN = re.compile(r"\b(dh)[\s\-]?(\d{3})\b", re.I)


def parse(transcript: str) -> dict:
    """Trả slot theo hợp đồng giong_noi (docs/CONTRACTS.md)."""
    out = {"order_id": None, "confidence": 0.0, "evidence": "", "ask_back": True}
    candidates: list[tuple[int, str, float, str]] = []

    for m in _WRITTEN.finditer(transcript):
        candidates.append((m.end(), f"DH-{m.group(2)}", 0.95, m.group(0)))

    low = transcript.lower()
    search_from = 0
    while True:
        pos = low.find("đê hát", search_from)
        if pos < 0:
            break
        after_start = pos + len("đê hát")
        digits: list[str] = []
        last_end = after_start
        for m_tok in re.finditer(r"[^\s,.!?]+", low[after_start:]):
            tok = m_tok.group(0)
            if tok in WORD2DIGIT:
                digits.append(WORD2DIGIT[tok])
                last_end = after_start + m_tok.end()
                if len(digits) == 3:
                    break
            elif tok in FILLERS:
                continue
            else:
                break
        if len(digits) == 3:
            candidates.append((last_end, "DH-" + "".join(digits), 0.8, transcript[pos:last_end]))
        search_from = after_start

    if candidates:
        # Khách tự sửa mã trong cùng cuộc gọi -> lấy mã nói sau cùng.
        _, oid, conf, span = max(candidates, key=lambda c: c[0])
        out.update(order_id=oid, confidence=conf, evidence=span, ask_back=False)
    return out
