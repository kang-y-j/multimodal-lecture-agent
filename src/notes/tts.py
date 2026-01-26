# src/nodes/tts.py
from openai import OpenAI
from ..state import LectureState

client = OpenAI()


def node_tts_stub(state: LectureState) -> LectureState:
    idx = state["acc_step"]
    slide = state["slides"][idx]

    slide["audio_path"] = f"audio/slide_{idx}.mp3"
    state["slides"][idx] = slide
    return state
