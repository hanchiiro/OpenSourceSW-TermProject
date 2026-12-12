import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread("images/test.jpg")

if image is None:
    print("이미지를 불러오지 못했습니다.")

else:
    print("이미지를 정상적으로 불러왔습니다.")

    height, width = image.shape[:2]
    print("이미지 크기:", width, "x", height)

    average_color = np.mean(image, axis=(0, 1))
    average_color = average_color.astype(int)

    print("평균 BGR 색상:", average_color)

    color_image = np.zeros((300, 300, 3), dtype=np.uint8)
    color_image[:] = average_color

    resized = cv2.resize(image, (800, 600))

    cv2.imshow("Original Image", resized)
    cv2.imshow("Average Color", color_image)

    b, g, r = cv2.split(image)

    blue_hist = cv2.calcHist([b], [0], None, [256], [0, 256])
    green_hist = cv2.calcHist([g], [0], None, [256], [0, 256])
    red_hist = cv2.calcHist([r], [0], None, [256], [0, 256])

    plt.figure(figsize=(10, 4))

    plt.plot(blue_hist, label="Blue")
    plt.plot(green_hist, label="Green")
    plt.plot(red_hist, label="Red")

    plt.title("BGR Color Histogram")
    plt.xlabel("Pixel Value")
    plt.ylabel("Pixel Count")
    plt.legend()
    plt.grid()

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    brightness = np.mean(gray)

    print("\n===== 사진 분석 결과 =====")
    print("평균 밝기:", round(brightness, 2))

    if brightness < 85:
        brightness_value = 25
        print("사진 상태: 어두운 편")

    elif brightness > 170:
        brightness_value = -20
        print("사진 상태: 밝은 편")

    else:
        brightness_value = 0
        print("사진 상태: 적절한 밝기")

    print("\n===== 추천 보정값 =====")
    print("밝기:", brightness_value)
    print("대비: +5")
    print("채도: +10")

    plt.show()
    cv2.waitKey(0)
    cv2.destroyAllWindows()