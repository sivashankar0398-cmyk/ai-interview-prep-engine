import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from state import InterviewCoachState
from agents.mock.prompts import get_mock_prompt

load_dotenv()

def mock_node(state: InterviewCoachState) -> dict:
    logs = state.get("agent_logs", []) or []
    
    # 1. Initialize a clean instance using the exact synced model name string
    llm = ChatOpenAI(
        base_url=os.getenv("VLLM_API_BASE_URL"),
        api_key=os.getenv("VLLM_API_KEY"),
        model=os.getenv("VLLM_MODEL_NAME"),
        temperature=0.4
    )
    
    user_msgs = [m for m in state["messages"] if m.__class__.__name__ == "HumanMessage"]
    turn_index = len(user_msgs)
    
    logs.append(f"⚙️ **Mock Examiner Agent** generating question sequence for Turn `{turn_index}`...")
    
    role = state.get("target_role", "Machine Learning Engineer")
    company = state.get("target_company", "Meta")
    level = state.get("experience_level", "Senior")
    
    response = llm.invoke([get_mock_prompt(turn_index, role, company, level)] + list(state["messages"]))
    
    return {
        "messages": [response],
        "current_turn": turn_index,
        "agent_logs": logs
    }