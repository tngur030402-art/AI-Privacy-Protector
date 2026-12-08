import tempfile
from pathlib import Path
import cv2
import numpy as np
import streamlit as st
from mosaic import protect
from video_processor import process_video

st.set_page_config(page_title='AI Privacy Protector', layout='wide')
st.title('AI Privacy Protector')
st.write('사진, 동영상 및 웹캠 촬영본의 얼굴을 자동으로 검출하여 보호 처리합니다.')

method = st.sidebar.radio('처리 방식', ['Mosaic', 'Blur', 'Circular Blur', 'Bounding Box'])
preview_only = method == 'Bounding Box'
if preview_only:
    st.sidebar.info('얼굴 검출 영역 미리보기입니다. 얼굴은 가려지지 않습니다.')
strength = st.sidebar.slider('처리 강도', 5, 50, 20, disabled=preview_only)
st.sidebar.caption('얼굴 검출이 누락될 수 있으므로 공유 전에 결과를 직접 확인하세요.')


def render_image_result(frame, download_name='protected.png'):
    """이미지 프레임에 보호 처리를 적용하고 원본과 비교 출력합니다."""
    result, count = protect(frame, strength, method)
    a, b = st.columns(2)
    a.image(frame, channels='BGR', caption='원본')
    b.image(result, channels='BGR', caption='검출 영역 미리보기' if preview_only else '처리 결과')
    st.write(f'검출된 얼굴: {count}개')
    if count == 0 and not preview_only:
        st.warning('검출된 얼굴이 없어 얼굴 보호 처리를 적용하지 못했습니다.')
    if preview_only or count == 0:
        return

    ok, encoded = cv2.imencode('.png', result)
    if ok:
        st.download_button('결과 다운로드', encoded.tobytes(), download_name, 'image/png')


tab_upload, tab_webcam = st.tabs(['파일 업로드 (사진 / 동영상)', '웹캠 사진 촬영'])

def clear_video_result():
    st.session_state.pop('video_result', None)


with tab_upload:
    file = st.file_uploader(
        '사진 또는 동영상 업로드', type=['jpg', 'jpeg', 'png', 'mp4', 'avi', 'mov'],
        on_change=clear_video_result,
    )
    if file:
        suffix = Path(file.name).suffix.lower()
        if suffix in ['.jpg', '.jpeg', '.png']:
            frame = cv2.imdecode(np.frombuffer(file.getvalue(), np.uint8), cv2.IMREAD_COLOR)
            if frame is None:
                st.error('이미지를 읽을 수 없습니다.')
            else:
                render_image_result(frame, 'protected.png')
        elif preview_only:
            st.info('검출 영역 미리보기는 사진 업로드와 웹캠 촬영에서 사용할 수 있습니다.')
        elif st.button('동영상 처리 시작'):
            clear_video_result()
            progress = st.progress(0, text='동영상 처리 준비 중...')

            def update_progress(processed: int, total: int) -> None:
                if total > 0:
                    percent = min(99, processed * 100 // total)
                    previous = min(99, (processed - 1) * 100 // total)
                    if processed == 1 or percent != previous:
                        progress.progress(percent, text=f'동영상 처리 중... {percent}%')
                elif processed == 1 or processed % 30 == 0:
                    progress.progress(0, text=f'동영상 처리 중... {processed}개 프레임 완료')

            try:
                with tempfile.TemporaryDirectory() as folder:
                    source = Path(folder) / ('input' + suffix)
                    target = Path(folder) / 'protected.mp4'
                    source.write_bytes(file.getvalue())
                    frames, undetected = process_video(
                        source, target, strength, method, update_progress
                    )
                    video_bytes = target.read_bytes()
            except (ValueError, OSError, cv2.error) as error:
                progress.empty()
                st.error(f'동영상 처리 실패 ({error})')
            else:
                progress.progress(100, text='동영상 처리 완료')
                st.session_state.video_result = (method, strength, frames, undetected, video_bytes)

        saved = st.session_state.get('video_result')
        if saved and saved[:2] == (method, strength):
            _, _, frames, undetected, video_bytes = saved
            st.success(f'{frames}개 프레임의 변환 완료 (음성 제외)')
            if undetected:
                st.warning(f'{undetected}개 프레임에서 얼굴이 검출되지 않았습니다.')
            if undetected < frames:
                st.download_button('동영상 다운로드', video_bytes, 'protected.mp4', 'video/mp4')

with tab_webcam:
    st.write('카메라 권한을 허용한 뒤 촬영 버튼을 누르면 즉시 얼굴에 보호 효과가 적용됩니다.')
    camera_photo = st.camera_input('웹캠 촬영')
    if camera_photo is not None:
        cam_frame = cv2.imdecode(
            np.frombuffer(camera_photo.getvalue(), np.uint8), cv2.IMREAD_COLOR
        )
        if cam_frame is None:
            st.error('카메라 이미지를 읽을 수 없습니다.')
        else:
            render_image_result(cam_frame, 'webcam_protected.png')
