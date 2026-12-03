# AI Privacy Protector

OpenCV의 Haar Cascade 얼굴 검출기를 활용하여 사진과 동영상 속 얼굴에 모자이크 또는 블러를 적용하는 개인정보 보호 프로그램이다.

## 주요 기능
- 이미지 및 동영상 업로드
- 얼굴 자동 검출, 모자이크 및 블러 강도 조절
- 이미지 처리 전후 비교 및 결과 다운로드
- 동영상 프레임별 처리 및 저장 (음성 제외)

## 실행 방법
Python 3.11 권장. 프로젝트 폴더에서 다음 명령을 실행한다.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## 사용 패키지
- Streamlit 1.41.1
- OpenCV 4.10.0.84
- NumPy 1.26.4

## 파일 구성
- app.py: 사용자 인터페이스 및 파일 처리
- mosaic.py: 얼굴 검출 및 영상 처리 모듈
- requirements.txt: 패키지 설치 정보

## 데모
실제 실행 후 캡처한 결과 이미지를 demo.png로 저장하고 아래 주석을 이미지 링크로 변경한다.
<!-- ![실행 결과](demo.png) -->

## 한계
정면 얼굴 중심의 검출 방식으로 옆모습이나 가려진 얼굴은 누락될 수 있다. 공유 전 결과를 직접 확인해야 한다. 동영상은 음성을 보존하지 않는다.

## 참고 자료
- OpenCV 얼굴 검출: https://docs.opencv.org/4.x/db/d28/tutorial_cascade_classifier.html
- OpenCV 이미지 처리: https://docs.opencv.org/4.x/d4/d13/tutorial_py_filtering.html
- Streamlit: https://docs.streamlit.io/
