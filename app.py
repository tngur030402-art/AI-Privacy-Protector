import tempfile
from pathlib import Path
import cv2
import numpy as np
import streamlit as st
from mosaic import protect

st.set_page_config(page_title='AI Privacy Protector', layout='wide')
st.title('AI Privacy Protector')
st.write('사진과 동영상의 얼굴을 자동으로 모자이크 처리합니다.')
method = st.sidebar.radio('처리 방식', ['Mosaic', 'Blur','Circular Blur', 'Bounding Box'])
strength = st.sidebar.slider('처리 강도', 5, 50, 20)
file = st.file_uploader('사진 또는 동영상 업로드', type=['jpg', 'jpeg', 'png', 'mp4', 'avi', 'mov'])
st.caption('얼굴 검출이 누락될 수 있으므로 공유 전에 결과를 직접 확인하세요.')
if file:
    suffix = Path(file.name).suffix.lower()
    if suffix in ['.jpg', '.jpeg', '.png']:
        frame = cv2.imdecode(np.frombuffer(file.getvalue(), np.uint8), cv2.IMREAD_COLOR)
        if frame is None:
            st.error('이미지를 읽을 수 없습니다.')
        else:
            result, count = protect(frame, strength, method)
            a, b = st.columns(2)
            a.image(frame, channels='BGR', caption='원본')
            b.image(result, channels='BGR', caption='처리 결과')
            st.write(f'검출된 얼굴: {count}개')
            ok, encoded = cv2.imencode('.png', result)
            if ok:
                st.download_button('결과 다운로드', encoded.tobytes(), 'protected.png', 'image/png')
    elif st.button('동영상 처리 시작'):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / ('input' + suffix)
            target = Path(folder) / 'protected.mp4'
            source.write_bytes(file.getvalue())
            cap = cv2.VideoCapture(str(source))
            writer = None
            frames = 0
            try:
                if not cap.isOpened():
                    st.error('동영상을 열 수 없습니다.')
                else:
                    fps = cap.get(cv2.CAP_PROP_FPS) or 30
                    with st.spinner('동영상 처리 중...'):
                        while True:
                            ok, frame = cap.read()
                            if not ok:
                                break
                            if writer is None:
                                h, w = frame.shape[:2]
                                writer = cv2.VideoWriter(str(target), cv2.VideoWriter_fourcc(*'mp4v'), fps, (w, h))
                                if not writer.isOpened():
                                    st.error('동영상 저장 코덱을 사용할 수 없습니다.')
                                    break
                            result, _ = protect(frame, strength, method)
                            writer.write(result)
                            frames += 1
            finally:
                cap.release()
                if writer is not None:
                    writer.release()
            if frames and target.exists():
                st.success(f'{frames}개 프레임 처리 완료 (음성 제외)')
                st.download_button('동영상 다운로드', target.read_bytes(), 'protected.mp4', 'video/mp4')
            else:
                st.warning('처리된 프레임이 없습니다.')
