# FilmFrame: OpenCV Film Look & EXIF Gallery Frame Generator

## 1. 프로젝트 개요
**FilmFrame**은 디지털 카메라나 스마트폰으로 촬영한 일반 사진에 **아날로그 필름 카메라 특유의 색감·그레인(입자감)·비네팅 효과**를 적용하고, 사진 파일에 내장된 **EXIF 메타데이터(카메라 모델, 초점거리, 조리개, 셔터스피드, ISO)**를 자동으로 추출해 하단 갤러리 프레임으로 합성해 주는 Python 기반 CLI(Command Line Interface) 프로그램입니다.

복잡한 유료 보정 프로그램 없이 터미널 명령어 한 줄로 일관된 필름 톤 보정과 전시용 프레임을 빠르게 생성하는 것을 목표로 제작했습니다.

---

## 2. 주요 기능 및 동작 원리
* **필름 색감 에뮬레이션 (`processor/filters.py`)**
  * **Kodak (`kodak`)**: OpenCV BGR 채널의 Red·Green 게인을 높이고 Blue를 낮춰 따뜻하고 부드러운 필름 톤을 구현합니다.
  * **Fuji (`fuji`)**: Green·Blue 채널을 강조해 차분하고 청량한 필름 색감을 구현합니다.
  * **Mono (`mono`)**: 흑백 변환 후 암부 리프트(Fade) 처리를 적용해 클래식 흑백 필름 느낌을 냅니다.
* **필름 그레인 & 비네팅 (`processor/filters.py`)**
  * NumPy의 정규분포(`np.random.normal`) 기반 가우시안 노이즈를 합성해 자연스러운 필름 입자감을 추가합니다.
  * OpenCV의 `cv2.getGaussianKernel`로 2D 가우시안 마스크를 생성해 렌즈 주변부 광량 저하(비네팅) 효과를 구현합니다.
* **EXIF 메타데이터 자동 추출 및 프레임 렌더링 (`processor/frame.py`)**
  * Pillow(`ExifTags`)를 통해 원본 이미지의 카메라 제조사, 모델명, 초점거리, 조리개(F-number), 셔터스피드, ISO 값을 읽어옵니다. (EXIF 정보가 없는 이미지의 경우 기본 문구로 자동 대체됩니다.)
  * 이미지 해상도에 비례해 여백과 폰트 크기를 동적으로 계산하여 하단 흰색 갤러리 프레임을 생성합니다.
* **한글 경로 지원 (`main.py`)**
  * OpenCV 기본 입출력 함수의 한글 경로 오류를 방지하기 위해 `np.fromfile`과 `cv2.imdecode` / `cv2.imencode` 기반의 유니코드 입출력 함수를 구현했습니다.

---

## 3. 프로젝트 구조
유지보수와 확장성을 고려해 이미지 필터 처리와 프레임 렌더링 로직을 커스텀 패키지(`processor/`)로 분리했습니다.

```text
202434644_filmframe/
├── main.py                  # CLI 인자 파싱 및 전체 파이프라인 실행
├── requirements.txt         # 필수 외부 패키지 목록
├── README.md                # 프로젝트 설명서
├── processor/               # 커스텀 이미지 처리 패키지
│   ├── __init__.py
│   ├── filters.py           # OpenCV 기반 필름 톤, 그레인, 비네팅 모듈
│   └── frame.py             # Pillow 기반 EXIF 추출 및 갤러리 프레임 모듈
└── samples/                 # 데모용 원본 및 결과 이미지
    ├── input.jpg
    ├── output_demo.jpg
    ├── input2.jpg
    ├── output_demo2.jpg
    ├── input3.jpg
    └── output_demo3.jpg

### 윤성호 (202434644) - FilmFrame (`./202434644_filmframe`)
OpenCV와 Pillow를 활용해 사진에 필름 색감·그레인·비네팅을 적용하고, EXIF 메타데이터 기반의 갤러리 프레임을 자동 생성하는 CLI 프로그램입니다.