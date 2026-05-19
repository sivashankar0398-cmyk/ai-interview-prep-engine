import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, AIMessage
from state import InterviewCoachState
from agents.intake.prompts import INTAKE_SYSTEM_PROMPT

load_dotenv()

llm = ChatOpenAI(
    base_url=os.getenv("VLLM_API_BASE_URL"),
    api_key=os.getenv("VLLM_API_KEY"),
    model=os.getenv("VLLM_MODEL_NAME"),
    temperature=0.0
)

def intake_node(state: InterviewCoachState) -> dict:
    logs = state.get("agent_logs", []) or []
    logs.append("📥 **Intake Agent** reviewing user onboarding parameters...")
    
    response = llm.invoke([SystemMessage(content=INTAKE_SYSTEM_PROMPT)] + list(state["messages"]))
    
    # Simulating simple profile updates from the last message loop data
    last_content = state["messages"][-1].content.lower()
    role = state.get("target_role", "")
    company = state.get("target_company", "")
    
    return {
        "messages": [response],
        "current_turn": 0,
        "agent_logs": logs
    }