from collections.abc import Callable
from math import isfinite
from pathlib import Path

import cv2

from mosaic import protect


def process_video(
    source: Path,
    target: Path,
    strength: int = 20,
    method: str = 'Mosaic',
    on_progress: Callable[[int, int], None] | None = None,
) -> tuple[int, int]:
    """처리한 프레임 수와 얼굴이 검출되지 않은 프레임 수를 반환한다. 전체 프레임 수가 불명확하면 0을 전달한다."""
    capture = cv2.VideoCapture(str(source))
    writer = None
    processed = 0
    undetected = 0

    try:
        if not capture.isOpened():
            raise ValueError('동영상을 열 수 없습니다.')

        fps = capture.get(cv2.CAP_PROP_FPS)
        if not isfinite(fps) or fps <= 0:
            fps = 30

        frame_count = capture.get(cv2.CAP_PROP_FRAME_COUNT)
        total = int(frame_count) if isfinite(frame_count) and frame_count > 0 else 0

        while True:
            ok, frame = capture.read()
            if not ok:
                break

            if writer is None:
                height, width = frame.shape[:2]
                writer = cv2.VideoWriter(
                    str(target), cv2.VideoWriter_fourcc(*'mp4v'), fps, (width, height)
                )
                if not writer.isOpened():
                    raise ValueError('동영상 저장 코덱을 사용할 수 없습니다.')

            result, faces = protect(frame, strength, method)
            undetected += int(faces == 0)
            writer.write(result)
            processed += 1
            if on_progress is not None:
                on_progress(processed, total)

        if processed == 0:
            raise ValueError('처리된 프레임이 없습니다.')
        if total and processed < total:
            raise ValueError(f'영상 읽기가 중간에 종료됐습니다 ({processed}/{total} 프레임).')
    finally:
        capture.release()
        if writer is not None:
            writer.release()

    if not target.is_file() or target.stat().st_size == 0:
        raise ValueError('처리된 동영상 파일을 저장하지 못했습니다.')

    output = cv2.VideoCapture(str(target))
    try:
        if not output.isOpened():
            raise ValueError('저장한 동영상을 열 수 없습니다.')
        saved_frames = output.get(cv2.CAP_PROP_FRAME_COUNT)
        if isfinite(saved_frames) and saved_frames > 0 and int(saved_frames) != processed:
            raise ValueError('저장된 프레임 수가 처리된 프레임 수와 일치하지 않습니다.')
        if not output.read()[0]:
            raise ValueError('저장한 동영상의 첫 프레임을 읽을 수 없습니다.')
    finally:
        output.release()

    return processed, undetected
