# src/nodes/generate_script.py
from openai import OpenAI
from ..state import LectureState

client = OpenAI()


def node_generate_script_with_context(state: LectureState) -> LectureState:
    idx = state["acc_step"]
    slides = state["slides"]
    slide = slides[idx]

    prev_script = ""
    if idx > 0:
        prev_script = slides[idx - 1].get("script", "")

    prompt_cfg = state.get("prompt", {})
    tone = prompt_cfg.get("tone", "친절한 강의 톤")
    style = prompt_cfg.get("style", "핵심 위주 설명")

    system_prompt = f"""
너는 여러 슬라이드로 구성된 강의를 진행하는 AI 강사다.
이전 슬라이드의 흐름을 고려하여 자연스럽게 이어서 설명하라.

규칙:
- 중복된 도입부 금지
- 불릿/번호 금지
- 하나의 문단으로 작성
- 톤: {tone}
- 스타일: {style}
"""

    user_prompt = f"""
[이전 슬라이드 스크립트]
{prev_script}

[현재 슬라이드 내용]
제목: {slide['title']}
내용: {' '.join(slide['texts'])}
"""

    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.6,
        max_tokens=500
    )

    slide["script"] = resp.choices[0].message.content.strip()
    state["slides"][idx] = slide
    return state
