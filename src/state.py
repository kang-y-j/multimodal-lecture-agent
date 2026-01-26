from typing import List, Dict, TypedDict, Any


class SlideState(TypedDict, total=False):
    slide_index: int
    title: str
    texts: List[str]

    page_content: str
    script: str

    audio_path: str
    video_path: str


class LectureState(TypedDict, total=False):
    pptx_path: str
    work_dir: str

    prompt: Dict[str, Any]
    slides: List[SlideState]

    acc_step: int
    final_video_path: str
