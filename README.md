# AI Privacy Protector

OpenCV의 Haar Cascade 얼굴 검출기를 활용하여 사진, 동영상 및 웹캠 촬영본 속 얼굴을 자동으로 검출하고 모자이크·블러 등으로 비식별화하는 개인정보 보호 프로그램입니다.

## 주요 기능
- **다양한 입력 지원:** 이미지(`jpg`, `jpeg`, `png`), 동영상(`mp4`, `avi`, `mov`) 파일 업로드 및 웹캠 사진 촬영 지원
- **3가지 보호 필터와 검출 미리보기 제공:**
  - `Mosaic`: 픽셀 축소·확대 기반 사각형 모자이크
  - `Blur`: 가우시안 블러(Gaussian Blur) 처리
  - `Circular Blur`: 얼굴 영역에 맞춘 원형 블러 처리
  - `Bounding Box`: 검출된 얼굴 영역 테두리 미리보기 (사진에서만 사용하며 얼굴 가림 및 다운로드 없음)
- **강도 조절 및 결과 비교:** 사이드바 슬라이더로 모자이크/블러 강도 조절 및 처리 전후 원본 비교·다운로드 제공
- **동영상 프레임별 처리:** 동영상 전체 프레임을 순차 처리하며 실시간 진행률 표시 (음성 트랙 제외)

## 실행 방법
Python 3.11 환경을 권장합니다. 프로젝트 루트 폴더에서 아래 명령어를 순서대로 실행합니다.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## 사용 패키지 및 버전
- `Streamlit` 1.41.1
- `OpenCV (opencv-python)` 4.10.0.84
- `NumPy` 1.26.4

## 파일 구성
- `app.py`: Streamlit 기반 웹 인터페이스, 파일 업로드 및 웹캠 촬영 입출력 처리
- `mosaic.py`: Haar Cascade 얼굴 검출, 보호 필터 및 검출 영역 표시
- `video_processor.py`: 동영상 프레임 추출, 보호 필터 적용 및 진행률 콜백 처리 모듈
- `requirements.txt`: 실행에 필요한 파이썬 패키지 및 버전 명시

## 데모
사용 허가를 받은 사진이나 영상을 업로드한 뒤 처리 방식을 선택합니다. 동영상은 **동영상 처리 시작** 버튼을 누르면 진행률과 얼굴이 검출되지 않은 프레임 수를 확인할 수 있습니다. 변환이 끝나면 결과를 확인한 뒤 다운로드하세요.

## 한계점 및 주의사항
- 영상의 전체 프레임 수는 파일 메타데이터에서 읽습니다. 전체 프레임 수를 알 수 없는 파일은 중간 디코딩 실패를 정상 종료와 구분하기 어려울 수 있습니다.
- 정면 얼굴 중심의 Haar Cascade 분류기를 사용하므로 옆모습이나 일부 가려진 얼굴, 어두운 조명의 얼굴은 검출이 누락될 수 있습니다. 외부 공유 전 반드시 결과를 직접 확인해야 합니다.
- OpenCV `VideoWriter`를 통한 프레임 단위 인코딩 방식으로 동영상 처리 시 원본의 음성(오디오) 트랙은 보존되지 않습니다.

## 참고 자료
- OpenCV Haar Cascade 얼굴 검출: https://docs.opencv.org/4.x/db/d28/tutorial_cascade_classifier.html
- OpenCV 이미지 필터링(Blur/Resize): https://docs.opencv.org/4.x/d4/d13/tutorial_py_filtering.html
- Streamlit 공식 문서 (`st.camera_input`, `st.progress`): https://docs.streamlit.io/
