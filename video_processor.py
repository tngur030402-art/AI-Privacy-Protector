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
) -> int:
    """처리된 프레임 수를 반환한다. 전체 프레임 수가 불명확하면 0을 전달한다."""
    capture = cv2.VideoCapture(str(source))
    writer = None
    processed = 0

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

            result, _ = protect(frame, strength, method)
            writer.write(result)
            processed += 1
            if on_progress is not None:
                on_progress(processed, total)

        if processed == 0:
            raise ValueError('처리된 프레임이 없습니다.')
    finally:
        capture.release()
        if writer is not None:
            writer.release()

    if not target.is_file() or target.stat().st_size == 0:
        raise ValueError('처리된 동영상 파일을 저장하지 못했습니다.')

    return processed
