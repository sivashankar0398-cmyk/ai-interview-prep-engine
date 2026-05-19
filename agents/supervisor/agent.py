import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from state import InterviewCoachState
from agents.supervisor.prompts import SUPERVISOR_EVALUATION_PROMPT

load_dotenv()

llm = ChatOpenAI(
    base_url=os.getenv("VLLM_API_BASE_URL"),
    api_key=os.getenv("VLLM_API_KEY"),
    model=os.getenv("VLLM_MODEL_NAME"),
    temperature=0.0
)

def supervisor_node(state: InterviewCoachState) -> dict:
    logs = state.get("agent_logs", []) or []
    logs.append("⚡ **Supervisor Router** analyzing structural graph phase parameters...")
    
    # Safe check on conversational turn length
    user_msgs = [m for m in state["messages"] if m.__class__.__name__ == "HumanMessage"]
    
    if len(user_msgs) == 0:
        intent = "INTAKE"
    elif len(user_msgs) >= 4:
        intent = "CURATION"
    else:
        intent = "MOCK_INTERVIEW"
        
    logs.append(f"🎯 State evaluation locked routing intent path as: `{intent}`")
    return {
        "current_intent": intent,
        "agent_logs": logs
    }