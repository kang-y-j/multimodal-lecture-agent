from pptx import Presentation
from ..state import LectureState, SlideState
from ..utils import clean_text


def node_parse_ppt(state: LectureState) -> LectureState:
    ppt = Presentation(state["pptx_path"])
    slides: list[SlideState] = []

    for idx, slide in enumerate(ppt.slides):
        texts = []
        title = ""

        for shape in slide.shapes:
            if shape.has_text_frame:
                txt = clean_text(
                    " ".join(p.text for p in shape.text_frame.paragraphs)
                )
                if not txt:
                    continue
                if not title:
                    title = txt
                else:
                    texts.append(txt)

        slides.append({
            "slide_index": idx,
            "title": title,
            "texts": texts,
            "page_content": "",
            "script": ""
        })

    state["slides"] = slides
    state["acc_step"] = 0
    return state