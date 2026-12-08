# AI Privacy Protector

## 1. 프로젝트 개요
**AI Privacy Protector**는 OpenCV의 Haar Cascade 얼굴 검출기를 활용하여 이미지, 동영상 및 웹캠 촬영 영상 속 사람의 얼굴을 자동으로 인식하고, 모자이크·블러 등으로 비식별화하는 개인정보 보호 프로그램입니다.

### 주요 기능
- **다양한 입력 지원:** 이미지(`jpg`, `jpeg`, `png`), 동영상(`mp4`, `avi`, `mov`) 파일 업로드 및 웹캠(`st.camera_input`) 실시간 촬영 지원
- **4가지 비식별화 필터 제공:**
  - `Mosaic`: 픽셀 축소·확대 기반 사각형 모자이크 처리
  - `Blur`: 가우시안 블러(Gaussian Blur) 처리
  - `Circular Blur`: 얼굴 윤곽에 맞춘 원형 블러 처리
  - `Bounding Box`: 검출된 얼굴 영역 테두리 미리보기
- **강도 조절 및 결과 다운로드:** 사이드바 슬라이더를 통한 모자이크·블러 강도 실시간 조절, 원본·결과 비교 뷰 및 처리 결과물 다운로드 지원
- **동영상 프레임 단위 처리:** 동영상 전체 프레임을 순차 처리하며 실시간 진행률(`st.progress`) 표시

### 파일 구성
- `app.py`: Streamlit 기반 웹 UI 및 이미지·동영상·웹캠 입출력 제어
- `mosaic.py`: Haar Cascade 얼굴 검출 및 4가지 비식별화 필터 적용 모듈
- `video_processor.py`: 동영상 프레임 추출, 필터 적용 및 진행률 처리 모듈
- `requirements.txt`: 프로젝트 실행에 필요한 패키지 및 버전 명시
- `demo.png`: 프로그램 실행 결과 데모 스크린샷

---

## 2. 데모 및 실행 예시
![AI Privacy Protector 실행 결과](demo.png)

> **참고:** 정면 얼굴 중심의 Haar Cascade 분류기를 사용하므로 측면 얼굴이나 가려진 얼굴, 어두운 환경에서는 검출이 누락될 수 있으며, OpenCV `VideoWriter` 처리 특성상 동영상 결과물에는 원본 오디오 트랙이 포함되지 않습니다.

---

## 3. 사용한 패키지 및 버전
본 프로젝트는 **Python 3.11 이상** 환경에서 아래 패키지를 사용합니다.

| 패키지명 | 버전 | 용도 |
| :--- | :--- | :--- |
| `streamlit` | `1.41.1` | 웹 인터페이스 구현 및 파일·웹캠 입출력 |
| `opencv-python` | `4.10.0.84` | Haar Cascade 얼굴 검출 및 이미지·동영상 필터 처리 |
| `numpy` | `1.26.4` | 이미지·프레임 배열 연산 및 원형 마스크 생성 |

### 패키지 설치 방법 (Install)
프로젝트 최상단 폴더(`requirements.txt`가 위치한 경로)에서 아래 명령어를 실행하여 필요한 패키지를 일괄 설치합니다.

```bash
python -m pip install -r requirements.txt
```
*(Windows 환경에서 `python` 명령어가 인식되지 않을 경우 `py -m pip install -r requirements.txt`를 사용합니다.)*

---

## 4. 실행 방법

### 1단계: 저장소 복제 및 폴더 이동
```bash
git clone https://github.com/tngur030402-art/AI-Privacy-Protector.git
cd AI-Privacy-Protector
```

### 2단계: 필수 패키지 설치
```bash
python -m pip install -r requirements.txt
```

### 3단계: Streamlit 웹 애플리케이션 실행
```bash
python -m streamlit run app.py
```
- 명령어 실행 후 기본 웹 브라우저가 자동으로 열리며 실행 화면이 표시됩니다.
- 브라우저가 자동으로 열리지 않을 경우 터미널에 출력되는 `Local URL: http://localhost:8501` 주소를 브라우저 주소창에 입력합니다.
- 종료하려면 터미널 창에서 `Ctrl + C`를 누릅니다.

### 4단계: 프로그램 사용 순서
1. 좌측 사이드바에서 적용할 비식별화 방식(`Mosaic`, `Blur`, `Circular Blur`, `Bounding Box`)과 강도 슬라이더 값을 조절합니다.
2. 상단 탭에서 **이미지 업로드**, **동영상 업로드**, 또는 **웹캠 촬영** 중 원하는 방식을 선택합니다.
3. 얼굴 인식 및 비식별화 처리가 완료되면 원본과 결과 화면을 비교한 뒤 **다운로드** 버튼을 눌러 결과 파일을 저장합니다.

---

## 5. 참고 자료
- **OpenCV 공식 문서 (Haar Cascade 얼굴 검출):** https://docs.opencv.org/4.x/db/d28/tutorial_cascade_classifier.html
- **OpenCV 공식 문서 (이미지 필터링 및 블러 처리):** https://docs.opencv.org/4.x/d4/d13/tutorial_py_filtering.html
- **OpenCV 공식 문서 (비디오 읽기 및 저장 `VideoCapture` / `VideoWriter`):** https://docs.opencv.org/4.x/dd/d43/tutorial_py_video_display.html
- **Streamlit 공식 문서 (`st.camera_input`, `st.file_uploader`, `st.progress`):** https://docs.streamlit.io/
- **OpenCV 기본 내장 학습 모델 데이터:** `cv2.data.haarcascades + "haarcascade_frontalface_default.xml"`