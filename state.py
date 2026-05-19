import operator
from typing import Annotated, Sequence, TypedDict
from langchain_core.messages import BaseMessage

class InterviewCoachState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], operator.add]
    target_role: str
    target_company: str
    experience_level: str
    
    # State flags: 
    # 0 = Intake Profile, 1 = Conceptual Question, 2 = System Design, 3 = Behavioral, 4 = Curation Ready
    current_turn: int 
    current_intent: str # INTAKE, MOCK_INTERVIEW, CURATION, UNKNOWN
    agent_logs: list     # Trace logs rendered to Streamlit side panel