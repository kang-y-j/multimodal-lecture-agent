from langgraph.graph import StateGraph, END
from .state import LectureState
from .nodes.parse import node_parse_ppt
from .nodes.search import node_search_stub
from .nodes.generate_script import node_generate_script_with_context
from .nodes.tts import node_tts_stub


def router(state: LectureState) -> str:
    idx = state["acc_step"]
    total = len(state["slides"])
    return "CONTINUE" if idx < total - 1 else "DONE"


def step_forward(state: LectureState) -> LectureState:
    state["acc_step"] += 1
    return state


def build_graph():
    workflow = StateGraph(LectureState)

    workflow.add_node("parse", node_parse_ppt)
    workflow.add_node("search", node_search_stub)
    workflow.add_node("script", node_generate_script_with_context)
    workflow.add_node("tts", node_tts_stub)
    workflow.add_node("step", step_forward)

    workflow.set_entry_point("parse")
    workflow.add_edge("parse", "search")
    workflow.add_edge("search", "script")
    workflow.add_edge("script", "tts")
    workflow.add_edge("tts", "step")

    workflow.add_conditional_edges(
        "step",
        router,
        {
            "CONTINUE": "search",
            "DONE": END
        }
    )

    return workflow.compile()