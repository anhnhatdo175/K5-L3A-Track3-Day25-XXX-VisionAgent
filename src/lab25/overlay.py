"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    x1, y1, x2, y2 = map(float, box)
    return [round(x1 * img_w / 1000), round(y1 * img_h / 1000),
            round(x2 * img_w / 1000), round(y2 * img_h / 1000)]


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    with Image.open(image_path) as src:
        img = ImageOps.exif_transpose(src).convert("RGB")
    w, h = img.size
    draw = ImageDraw.Draw(img)
    width = max(3, round(min(w, h) / 200))  # nét dày tỉ lệ với ảnh, tối thiểu 3 px
    font = ImageFont.load_default()

    for box, color, label in ((gold_box, GOLD_COLOR, "GOLD"), (pred_box, PRED_COLOR, "PRED")):
        if not box:
            continue
        x1, y1, x2, y2 = norm1000_to_pixels(box, w, h)
        draw.rectangle([x1, y1, x2, y2], outline=color, width=width)
        # nhãn nằm trên cạnh trên của box (hoặc ngay bên trong nếu box sát mép trên)
        tx1, ty1, tx2, ty2 = draw.textbbox((0, 0), label, font=font)
        tw, th = tx2 - tx1, ty2 - ty1
        ly = y1 - th - 4 if y1 - th - 4 >= 0 else y1 + width
        draw.rectangle([x1, ly, x1 + tw + 4, ly + th + 4], fill=color)
        draw.text((x1 + 2, ly + 2 - ty1), label, fill=(255, 255, 255), font=font)

    if caption:
        cx1, cy1, cx2, cy2 = draw.textbbox((0, 0), caption, font=font)
        draw.rectangle([0, 0, cx2 - cx1 + 8, cy2 - cy1 + 8], fill=(0, 0, 0))
        draw.text((4, 4 - cy1), caption, fill=(255, 255, 255), font=font)

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, "PNG")
    return out_path
