from PIL import Image, ImageDraw, ImageFont, ExifTags
import numpy as np


def extract_exif_info(image_path: str) -> tuple[str, str]:
    """이미지에서 카메라 모델명과 촬영 설정(EXIF)을 추출합니다."""
    try:
        pil_img = Image.open(image_path)
        exif_raw = pil_img._getexif()
        if not exif_raw:
            return "FILMFRAME STUDIO", "OpenCV Film Emulation"

        exif = {ExifTags.TAGS.get(k, k): v for k, v in exif_raw.items()}
        make = str(exif.get("Make", "")).strip()
        model = str(exif.get("Model", "CAMERA")).strip()
        camera_title = model if make.lower() in model.lower() else f"{make} {model}".strip()

        focal = exif.get("FocalLength")
        f_num = exif.get("FNumber")
        iso = exif.get("ISOSpeedRatings")
        exp = exif.get("ExposureTime")

        details = []
        if focal:
            details.append(f"{int(float(focal))}mm")
        if f_num:
            details.append(f"f/{float(f_num):.1f}")
        if exp:
            exp_val = float(exp)
            details.append(f"1/{int(round(1/exp_val))}s" if exp_val < 1 else f"{exp_val:.1f}s")
        if iso:
            details.append(f"ISO {iso}")

        subtitle = "  |  ".join(details) if details else "Shot on Digital"
        return camera_title or "FILMFRAME STUDIO", subtitle
    except Exception:
        return "FILMFRAME STUDIO", "OpenCV Film Emulation"


def create_gallery_frame(image_bgr: np.ndarray, title: str, subtitle: str) -> np.ndarray:
    """하단에 흰색 여백과 EXIF 텍스트가 들어간 갤러리 프레임을 생성합니다."""
    img_rgb = image_bgr[:, :, ::-1]
    pil_img = Image.fromarray(img_rgb)
    w, h = pil_img.size

    border_side = int(w * 0.04)
    border_top = int(w * 0.04)
    border_bottom = int(h * 0.16)

    new_w = w + border_side * 2
    new_h = h + border_top + border_bottom
    canvas = Image.new("RGB", (new_w, new_h), (250, 250, 250))
    canvas.paste(pil_img, (border_side, border_top))

    draw = ImageDraw.Draw(canvas)
    title_size = max(18, int(w * 0.028))
    sub_size = max(14, int(w * 0.018))

    try:
        font_title = ImageFont.truetype("arial.ttf", title_size)
        font_sub = ImageFont.truetype("arial.ttf", sub_size)
    except OSError:
        font_title = ImageFont.load_default()
        font_sub = ImageFont.load_default()

    center_x = new_w // 2
    text_y_start = border_top + h + int(border_bottom * 0.28)

    draw.text((center_x, text_y_start), title, fill=(30, 30, 30), font=font_title, anchor="mm")
    draw.text(
        (center_x, text_y_start + int(title_size * 1.4)),
        subtitle,
        fill=(110, 110, 110),
        font=font_sub,
        anchor="mm",
    )

    return np.array(canvas)[:, :, ::-1]