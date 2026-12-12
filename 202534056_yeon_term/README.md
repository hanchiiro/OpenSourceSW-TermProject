# term_project
A simple Python project that analyzes image colors and recommends basic color correction values using OpenCV.

## 1. Project Overviw
**Photo Color Analyzer** is an open-source project that analyzes the overall color characteristics of an image.

It calculates the average color and brightness, visualizes color distribution through histograms, and recommends basic color correction values.

---

## 2. Main Features
* **Image Upload & Loading:**
* **Color distribution analysis**
* **Brightness analysis**
* **Color correction value recommendation**

---

## 3. Technologies

* **Python:** 3.14.7
* **OpenCV:** 4.10.0.84
* **Numpy:** 2.5.5
* **Matplotlib:** 3.11.2

---

## 4. Development Plan

* Set up Python development.
* Implement image loading and color analysis.
* Added BGR color histogram visualizetion.
* Implemented brightness analysis.
* Added basic color correction value recommendations.

---

## 5. Install the required libraries

```bash
pip install opencv-python numpy matplotlib
```

Place an image file at `images/test.jpg`.

Run the program:

```bash
python main.py
```

---

## 6. Execution Results

### 6.1 Original Image

![Original Image](result/original_image.jpg)

### 6.2 Average Color

![Average Color](result/average_color.png)

### 6.3 Color Histogram

![Color Histogram](result/histogram.png)

### 6.4 Analysis Result

![Analysis Result](result/analysis_result.png)

---

## 7. Notes

- The program analysis images but does not modify the original image.
- Brightness recommendations are based on simple thresholds.
- Contrast and saturation values are fixed example recommendations.
