import cv2
import numpy as np

from scanner import (
    load_image,
    resize_preview,
    detect_document,
    perspective_transform,
    apply_scan_filters
)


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