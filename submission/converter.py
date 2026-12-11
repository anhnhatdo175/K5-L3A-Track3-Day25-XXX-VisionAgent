"""converter.py — quy đổi box thô của model về chuẩn DUY NHẤT của Lab 25:
[xmin, ymin, xmax, ymax] trong hệ 0–1000.

Điền 2 hằng số theo KẾT QUẢ convention_probe.json (đừng đoán!), rồi hoàn thiện to_standard_box.
Script chấm của TA import file này và kiểm tra nó khớp với convention_probe.json.
"""

# Kết quả thăm dò trên Qwen3-VL-4B (xem convention_probe.json -> inferred_scale / inferred_order).
# CHƯA XÁC NHẬN: giá trị tạm theo READING.md. Chạy `python src/run_lab.py probe` trên endpoint thật,
# rồi sửa 2 dòng dưới cho khớp inferred_scale / inferred_order trong convention_probe.json.
INFERRED_SCALE = "norm1000"  # "norm1000" | "relative01" | "absolute_pixels"
INFERRED_ORDER = "xyxy"      # "xyxy" | "yxyx"


def to_standard_box(raw_box, img_w, img_h):
    """raw_box (4 số theo quy ước của model) -> [xmin, ymin, xmax, ymax] 0–1000 (float).

    - Đổi thứ tự trục theo INFERRED_ORDER, đổi thang đo theo INFERRED_SCALE
      (absolute_pixels: chia cho img_w / img_h rồi × 1000).
    - Sắp xếp lại để xmin <= xmax, ymin <= ymax; clip vào [0, 1000].
    """
    a, b, c, d = map(float, raw_box)
    # 1) Thứ tự trục -> (x1, y1, x2, y2)
    if INFERRED_ORDER == "yxyx":
        x1, y1, x2, y2 = b, a, d, c
    else:
        x1, y1, x2, y2 = a, b, c, d
    # 2) Thang đo -> 0–1000
    if INFERRED_SCALE == "relative01":
        fx = fy = 1000.0
    elif INFERRED_SCALE == "absolute_pixels":
        fx, fy = 1000.0 / img_w, 1000.0 / img_h
    else:  # norm1000
        fx = fy = 1.0
    # 3) Góc bị đảo -> sắp lại; toạ độ ngoài biên -> clip
    x1, x2 = sorted((x1 * fx, x2 * fx))
    y1, y2 = sorted((y1 * fy, y2 * fy))
    return [min(1000.0, max(0.0, v)) for v in (x1, y1, x2, y2)]
