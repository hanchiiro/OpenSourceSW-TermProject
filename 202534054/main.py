import cv2
import numpy as np


def load_image(path):
    try:
        data = np.fromfile(path, dtype=np.uint8)
    except OSError:
        raise ValueError("Image file not found or inaccessible.")

    if data.size == 0:
        raise ValueError("Image file is empty.")

    image = cv2.imdecode(data, cv2.IMREAD_COLOR)

    if image is None:
        raise ValueError("Invalid or corrupted image file.")

    if min(image.shape[:2]) < 32:
        raise ValueError("Image is too small.")

    return image


def resize_preview(image):
    h, w = image.shape[:2]
    scale = min(1000 / w, 700 / h, 1.0)

    return cv2.resize(
        image,
        (max(1, int(w * scale)),
         max(1, int(h * scale)))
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


def order_points(points):
    center = points.mean(axis=0)
    angles = np.arctan2(
        points[:, 1] - center[1],
        points[:, 0] - center[0]
    )

    ordered = points[np.argsort(angles)]
    start = np.argmin(ordered.sum(axis=1))

    return np.roll(ordered, -start, axis=0).astype(np.float32)


def perspective_transform(image, points):
    rect = order_points(points)
    tl, tr, br, bl = rect

    width_a = np.linalg.norm(br - bl)
    width_b = np.linalg.norm(tr - tl)
    width = max(2, int(max(width_a, width_b)))

    height_a = np.linalg.norm(tr - br)
    height_b = np.linalg.norm(tl - bl)
    height = max(2, int(max(height_a, height_b)))

    destination = np.array([
        [0, 0],
        [width - 1, 0],
        [width - 1, height - 1],
        [0, height - 1]
    ], dtype=np.float32)

    matrix = cv2.getPerspectiveTransform(
        rect, destination
    )

    scanned = cv2.warpPerspective(
        image, matrix, (width, height)
    )

    return scanned


def apply_scan_filters(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    kernel = np.ones((31, 31), np.uint8)

    background = cv2.morphologyEx(
        gray, cv2.MORPH_CLOSE, kernel
    )

    background = cv2.GaussianBlur(
        background, (31, 31), 0
    )

    enhanced = cv2.divide(
        gray, np.maximum(background, 1), scale=255
    )

    binary = cv2.adaptiveThreshold(
        enhanced,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31,
        12
    )

    return gray, enhanced, binary


def main():
    path = input("Enter image path: ").strip().strip('"')

    try:
        image = load_image(path)
    except (ValueError, cv2.error) as error:
        print(error)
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

        scanned = perspective_transform(image, document)

        gray, enhanced, binary = apply_scan_filters(scanned)

        cv2.imshow("Scanned Document", resize_preview(scanned))
        cv2.imshow("Grayscale", resize_preview(gray))
        cv2.imshow("Enhanced", resize_preview(enhanced))
        cv2.imshow("Black and White", resize_preview(binary))

        print("Document detected successfully.")
        print("Perspective correction completed.")
        print("Scan filters applied successfully.")

    else:
        print("Document not detected.")

    cv2.imshow("Original Image", resize_preview(image))
    cv2.imshow("Document Detection", resize_preview(result))

    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()