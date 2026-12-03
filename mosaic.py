import cv2


def protect(frame, strength=20, method='Mosaic'):
    detector = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = detector.detectMultiScale(gray, 1.1, 4, minSize=(24, 24))
    result = frame.copy()
    for x, y, w, h in faces:
        roi = result[y:y+h, x:x+w]
        if method == 'Blur':
            k = strength * 2 + 1
            roi = cv2.GaussianBlur(roi, (k, k), 0)
        else:
            small = cv2.resize(roi, (max(1, w//strength), max(1, h//strength)), interpolation=cv2.INTER_AREA)
            roi = cv2.resize(small, (w, h), interpolation=cv2.INTER_NEAREST)
        result[y:y+h, x:x+w] = roi
    return result, len(faces)
