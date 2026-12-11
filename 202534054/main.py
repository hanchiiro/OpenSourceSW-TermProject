import cv2
import numpy as np


def load_image(path):
    image = cv2.imdecode(
        np.fromfile(path, dtype=np.uint8),
        cv2.IMREAD_COLOR
    )
    return image


def main():
    path = input("Enter image path: ").strip('"')
    image = load_image(path)

    if image is None:
        print("Failed to load image.")
        return

    h, w = image.shape[:2]
    scale = min(1000 / w, 700 / h, 1.0)

    preview = cv2.resize(
        image,
        (int(w * scale), int(h * scale))
    )

    cv2.imshow("Original Image", preview)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()