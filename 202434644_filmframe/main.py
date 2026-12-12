import argparse
import os
import cv2
import numpy as np
from processor.filters import apply_film_tone, add_film_grain, add_vignette
from processor.frame import extract_exif_info, create_gallery_frame


def imread_unicode(path: str) -> np.ndarray:
    """한글 경로에서도 안전하게 이미지를 읽어옵니다."""
    data = np.fromfile(path, np.uint8)
    img = cv2.imdecode(data, cv2.IMREAD_COLOR)
    if img is None:
        raise FileNotFoundError(f"이미지를 불러올 수 없습니다: {path}")
    return img


def imwrite_unicode(path: str, img: np.ndarray) -> None:
    """한글 경로에서도 안전하게 이미지를 저장합니다."""
    ext = os.path.splitext(path)[1] or ".jpg"
    success, encoded = cv2.imencode(ext, img)
    if not success:
        raise IOError(f"이미지 저장에 실패했습니다: {path}")
    encoded.tofile(path)


def main():
    parser = argparse.ArgumentParser(description="OpenCV Film Look & EXIF Gallery Frame Generator")
    parser.add_argument("--input", required=True, help="원본 이미지 경로")
    parser.add_argument("--output", required=True, help="결과 이미지 저장 경로")
    parser.add_argument("--preset", choices=["kodak", "fuji", "mono"], default="kodak", help="필름 색감 프리셋")
    parser.add_argument("--grain", type=float, default=10.0, help="필름 그레인 강도 (기본값: 10.0)")
    parser.add_argument("--no-frame", action="store_true", help="하단 EXIF 프레임 생략")
    args = parser.parse_args()

    img = imread_unicode(args.input)
    title, subtitle = extract_exif_info(args.input)

    # 1. 필름 필터 적용
    img = apply_film_tone(img, preset=args.preset)
    if args.grain > 0:
        img = add_film_grain(img, intensity=args.grain)
    img = add_vignette(img, strength=0.3)

    # 2. 갤러리 프레임 적용
    if not args.no_frame:
        img = create_gallery_frame(img, title, subtitle)

    imwrite_unicode(args.output, img)
    print(f"[완료] 저장 위치: {args.output} (프리셋: {args.preset})")


if __name__ == "__main__":
    main()