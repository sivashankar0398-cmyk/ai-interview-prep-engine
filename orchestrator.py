from langgraph.graph import StateGraph, END
from state import InterviewCoachState
from agents.supervisor.agent import supervisor_node
from agents.intake.agent import intake_node
from agents.mock.agent import mock_node
from agents.curator.agent import curator_node

def routing_logic_edge(state: InterviewCoachState):
    intent = state["current_intent"]
    if intent == "INTAKE":
        return "intake_worker"
    elif intent == "MOCK_INTERVIEW":
        return "mock_worker"
    else:
        return "curator_worker"

# Build execution graph paths
builder = StateGraph(InterviewCoachState)

builder.add_node("supervisor", supervisor_node)
builder.add_node("intake_worker", intake_node)
builder.add_node("mock_worker", mock_node)
builder.add_node("curator_worker", curator_node)

builder.set_entry_point("supervisor")

builder.add_conditional_edges(
    "supervisor",
    routing_logic_edge,
    {
        "intake_worker": "intake_worker",
        "mock_worker": "mock_worker",
        "curator_worker": "curator_worker"
    }
)

builder.add_edge("intake_worker", END)
builder.add_edge("mock_worker", END)
builder.add_edge("curator_worker", END)

compiled_coach_graph = builder.compile()