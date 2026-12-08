import cv2
import numpy as np

# 얼굴 검출 모델을 전역에서 한 번만 로드
detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

if detector.empty():
    raise RuntimeError("Failed to load face detector")


def protect(frame, strength=20, method='Mosaic', show_boxes=False):
    if method not in ('Mosaic', 'Blur', 'Circular Blur', 'Bounding Box'):
        raise ValueError(f'지원하지 않는 처리 방식: {method}')
    strength = max(1, int(strength))

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = detector.detectMultiScale(
        gray, 1.1, 4, minSize=(24, 24)
    )

    result = frame.copy()

    for x, y, w, h in faces if method != 'Bounding Box' else ():
        roi = result[y:y+h, x:x+w]

        # 사각형 블러
        if method == 'Blur':
            k = strength * 2 + 1
            roi = cv2.GaussianBlur(roi, (k, k), 0)

        # 원형 블러
        elif method == 'Circular Blur':
            k = strength * 2 + 1
            blurred = cv2.GaussianBlur(roi, (k, k), 0)

            mask = np.zeros((h, w), dtype=np.uint8)
            center = (w // 2, h // 2)
            radius = min(w, h) // 2

            cv2.circle(mask, center, radius, 255, -1)
            roi = np.where(mask[:, :, None] > 0, blurred, roi)

        # 사각형 모자이크
        else:
            small = cv2.resize(
                roi,
                (max(1, w // strength), max(1, h // strength)),
                interpolation=cv2.INTER_AREA
            )
            roi = cv2.resize(
                small, (w, h),
                interpolation=cv2.INTER_NEAREST
            )

        result[y:y+h, x:x+w] = roi

    # 바운딩 박스 표시
    if method == 'Bounding Box' or show_boxes:
        for x, y, w, h in faces:
            cv2.rectangle(
                result, (x, y), (x+w, y+h), (0, 255, 0), 2
            )

    return result, len(faces)
