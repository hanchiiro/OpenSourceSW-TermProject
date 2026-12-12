import cv2
import numpy as np


def load_image(path):
    image = cv2.imdecode(
        np.fromfile(path, dtype=np.uint8),
        cv2.IMREAD_COLOR
    )
    return image


def resize_preview(image):
    h, w = image.shape[:2]
    scale = min(1000 / w, 700 / h, 1.0)

    return cv2.resize(
        image,
        (int(w * scale), int(h * scale))
    )


def detect_document(image):
    preview = resize_preview(image)

    gray = cv2.cvtColor(preview, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    h, w = gray.shape
    best = None
    best_area = 0

    for low, high in [(10, 30), (20, 60), (50, 150)]:
        edges = cv2.Canny(blurred, low, high)

        for size in (5, 7, 11):
            kernel = np.ones((size, size), np.uint8)

            closed = cv2.morphologyEx(
                edges, cv2.MORPH_CLOSE, kernel
            )

            contours, _ = cv2.findContours(
                closed,
                cv2.RETR_LIST,
                cv2.CHAIN_APPROX_SIMPLE
            )

            for contour in contours:
                area = cv2.contourArea(contour)

                if area < h * w * 0.1:
                    continue

                x, y, bw, bh = cv2.boundingRect(contour)

                if x <= 2 or y <= 2 or x + bw >= w - 2 or y + bh >= h - 2:
                    continue

                perimeter = cv2.arcLength(contour, True)

                approx = cv2.approxPolyDP(
                    contour, 0.02 * perimeter, True
                )

                if len(approx) == 4 and cv2.isContourConvex(approx):
                    area = cv2.contourArea(approx)

                    if area > best_area:
                        best = approx.reshape(4, 2).astype(np.float32)
                        best_area = area

    if best is not None:
        best[:, 0] *= image.shape[1] / w
        best[:, 1] *= image.shape[0] / h

    return best


def main():
    path = input("Enter image path: ").strip('"')
    image = load_image(path)

    if image is None:
        print("Failed to load image.")
        return

    document = detect_document(image)
    result = image.copy()

    if document is not None:
        cv2.polylines(
            result,
            [document.astype(np.int32)],
            True,
            (0, 255, 0),
            5
        )

        print("Document detected successfully.")

    else:
        print("Document not detected.")

    cv2.imshow("Original Image", resize_preview(image))
    cv2.imshow("Document Detection", resize_preview(result))

    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()