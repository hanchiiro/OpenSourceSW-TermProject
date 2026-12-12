# Auto Document Scanner

## 1. 프로젝트 개요

OpenCV를 활용한 자동 문서 스캔 프로그램이다.
스마트폰 등으로 촬영한 문서 사진에서 문서의 테두리를 자동으로 검출하고,
원근 및 기울기를 보정하여 스캔한 형태의 이미지로 변환한다.

Tkinter를 이용한 GUI를 통해 이미지를 불러오고,
다양한 스캔 효과를 적용하거나 결과 이미지를 저장할 수 있다.

## 2. 주요 기능

- 이미지 불러오기
- 문서 테두리 및 모서리 자동 검출
- 원근 및 기울기 보정
- 회색조 변환 (Grayscale)
- 그림자 완화 및 가독성 개선 (Enhanced)
- 흑백 이진화 (Black and White)
- GUI를 통한 필터 선택
- JPG 및 PNG 이미지 저장
- 잘못된 이미지 입력에 대한 예외 처리
- 한글 파일 경로 지원

## 3. 실행 예시

### 프로그램 실행 화면

![Demo](examples/demo.png)

### 원본 이미지 및 문서 검출

| Original Image | Document Detection |
| :---: | :---: |
| ![Original](examples/original.jpg) | ![Detection](examples/detection.png) |

### 원근 보정 및 스캔 효과

| Original Color | Enhanced | Black and White |
| :---: | :---: | :---: |
| ![Scanned](examples/scanned.png) | ![Enhanced](examples/enhanced.png) | ![Binary](examples/binary.png) |

## 4. 개발 환경 및 사용 라이브러리

| 항목 | 버전 | 용도 |
| --- | --- | --- |
| Python | 3.14.8 | 프로그램 개발 |
| opencv-python | 5.1.0.95 | 이미지 처리 및 문서 검출 |
| NumPy | 2.5.5 | 이미지 배열 및 좌표 계산 |
| Tkinter | Python 내장 모듈 | GUI 구현 |

## 5. 설치 및 실행 방법

프로젝트 폴더로 이동한 후 필요한 라이브러리를 설치한다.

```bash
cd 202534054
python -m pip install -r requirements.txt
```

### GUI 실행

```bash
python gui.py
```

1. Open Image 버튼으로 문서 사진을 선택한다.
2. 드롭다운 메뉴에서 원하는 스캔 효과를 선택한다.
3. Save Image 버튼으로 결과 이미지를 저장한다.

### 터미널 실행

```bash
python main.py
```

이미지 파일의 경로를 입력하면 처리 단계별 결과를 확인할 수 있다.

## 6. 이미지 처리 과정

1. 입력 이미지 크기 조절
2. Grayscale 변환 및 Gaussian Blur 적용
3. Canny Edge Detection을 이용한 윤곽선 검출
4. Morphological Closing을 이용한 윤곽선 연결
5. Contour 검출 및 사각형 영역 추출
6. 문서 모서리 좌표 정렬
7. Perspective Transform을 이용한 원근 보정
8. 스캔 필터 적용

## 7. 프로젝트 파일 구성

```text
202534054/
├── main.py
├── gui.py
├── scanner.py
├── requirements.txt
├── README.md
├── .gitignore
└── examples/
    ├── original.jpg
    ├── detection.png
    ├── scanned.png
    ├── enhanced.png
    ├── binary.png
    └── demo.png
```

- main.py: 터미널 기반 프로그램 실행
- gui.py: 그래픽 사용자 인터페이스 구현
- scanner.py: 문서 검출 및 이미지 처리 모듈
- requirements.txt: 사용 라이브러리 및 버전 정보
- examples: 실행 예시 이미지

## 8. 한계점

- 문서와 배경의 색상 차이가 작으면 검출 정확도가 떨어질 수 있다.
- 문서의 일부가 잘려 있거나 심하게 구겨진 경우 검출에 실패할 수 있다.
- 문서 내부의 사각형이나 주변 물체를 문서로 잘못 인식할 수 있다.

## 9. 관련 기술 문서 및 개발 지원

- OpenCV Documentation: https://docs.opencv.org/
- NumPy Documentation: https://numpy.org/doc/
- Tkinter Documentation: https://docs.python.org/3/library/tkinter.html
- OpenAI ChatGPT: 코드 작성, 알고리즘 개선, 오류 해결 및 문서 작성 지원

## 10. 개발자

- 학번: 202534054
- GitHub: hanchiiro

