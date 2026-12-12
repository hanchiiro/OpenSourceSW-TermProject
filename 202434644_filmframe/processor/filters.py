import cv2
import numpy as np


def apply_film_tone(image: np.ndarray, preset: str = "kodak") -> np.ndarray:
    """OpenCV 채널 조정을 통해 필름 톤 색감을 적용합니다."""
    img = image.astype(np.float32)

    if preset == "kodak":
        # 따뜻한 옐로우/레드 톤 강조 + 부드러운 대비
        img[:, :, 2] = np.clip(img[:, :, 2] * 1.08 + 5, 0, 255)  # R
        img[:, :, 1] = np.clip(img[:, :, 1] * 1.03 + 2, 0, 255)  # G
        img[:, :, 0] = np.clip(img[:, :, 0] * 0.92, 0, 255)      # B
    elif preset == "fuji":
        # 차분한 그린/블루 톤 강조
        img[:, :, 2] = np.clip(img[:, :, 2] * 0.96, 0, 255)      # R
        img[:, :, 1] = np.clip(img[:, :, 1] * 1.06 + 3, 0, 255)  # G
        img[:, :, 0] = np.clip(img[:, :, 0] * 1.05 + 4, 0, 255)  # B
    elif preset == "mono":
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        img = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR).astype(np.float32)

    # 살짝 빛바랜(fade) 필름 느낌을 위해 암부 리프트
    img = np.clip(img * 0.95 + 8, 0, 255)
    return img.astype(np.uint8)


def add_film_grain(image: np.ndarray, intensity: float = 12.0) -> np.ndarray:
    """가우시안 노이즈를 이용해 필름 그레인(입자감)을 추가합니다."""
    noise = np.random.normal(0, intensity, image.shape).astype(np.float32)
    noisy_img = np.clip(image.astype(np.float32) + noise, 0, 255)
    return noisy_img.astype(np.uint8)


def add_vignette(image: np.ndarray, strength: float = 0.35) -> np.ndarray:
    """렌즈 주변부 광량 저하(비네팅) 효과를 적용합니다."""
    rows, cols = image.shape[:2]
    kernel_x = cv2.getGaussianKernel(cols, cols * 0.5)
    kernel_y = cv2.getGaussianKernel(rows, rows * 0.5)
    kernel = kernel_y * kernel_x.T
    mask = kernel / kernel.max()
    mask = 1.0 - strength * (1.0 - mask)

    output = image.astype(np.float32)
    for i in range(3):
        output[:, :, i] *= mask
    return np.clip(output, 0, 255).astype(np.uint8)