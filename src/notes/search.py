# src/nodes/search.py
from ..state import LectureState


def node_search_stub(state: LectureState) -> LectureState:
    """
    실제 SerpAPI 대신 구조만 보여주는 Stub.
    """
    idx = state["acc_step"]
    slide = state["slides"][idx]

    slide["page_content"] += (
        f"\n(외부 검색을 통해 '{slide['title']}' 관련 배경 정보를 보강함)"
    )

    state["slides"][idx] = slide
    return state
