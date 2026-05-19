import os
from dotenv import load_dotenv
import streamlit as st
from tavily import TavilyClient
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from concurrent.futures import ThreadPoolExecutor

# Load local system environments
load_dotenv()

st.set_page_config(page_title="AI Prep Blueprint Engine", page_icon="🧠", layout="wide")

st.title("🧠 Automated Technical Strategy Blueprint Engine")
st.caption("Multi-Threaded Parallel Execution Dashboard Powered Locally via Your Fused Qwen Core")

# --- INITIALIZE FRONTEND STATE VALUES ---
if "github_results" not in st.session_state:
    st.session_state.github_results = "Awaiting execution blueprint parameters..."
if "topmate_results" not in st.session_state:
    st.session_state.topmate_results = "Awaiting execution blueprint parameters..."

st.markdown("### 🏢 Candidate Target Profile Intake")

# Horizontal inputs form grid layout
with st.form("profile_form"):
    col1, col2, col3 = st.columns(3)
    with col1:
        role = st.text_input("Target Role:", placeholder="e.g., Machine learning Engineer")
    with col2:
        company = st.text_input("Target Company:", placeholder="e.g., META")
    with col3:
        seniority = st.text_input("Seniority / Experience YOE:", placeholder="e.g., 3")
        
    submit_button = st.form_submit_button("GENERATE STRATEGY BLUEPRINT")

# --- THREAD WORKER FUNCTIONS ---
def run_web_search(role_param, company_param):
    """Worker Thread 1: Executes Tavily Scraper concurrently"""
    try:
        tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
        search_query = f"site:github.com {role_param} {company_param} interview preparation roadmap resources practice"
        search_response = tavily.search(query=search_query, max_results=3)
        
        web_links = []
        for res in search_response.get("results", []):
            snippet_text = res.get("content") or res.get("snippet") or "No description provided."
            title_text = res.get("title") or "GitHub Repository Link"
            url_text = res.get("url") or "https://github.com"
            web_links.append(f"• **[{title_text}]({url_text})**\n  *{snippet_text[:150]}...*\n")
        
        return "\n".join(web_links) if web_links else "No active repositories discovered."
    except Exception as e:
        return f"⚠️ Web search context exception occurred: {str(e)}"

def run_model_inference(role_param, company_param, seniority_param):
    """Worker Thread 2: Executes Qwen local inference concurrently"""
    try:
        llm = ChatOpenAI(
            base_url=os.getenv("VLLM_API_BASE_URL"),
            api_key=os.getenv("VLLM_API_KEY"),
            model=os.getenv("VLLM_MODEL_NAME"),
            temperature=0.2
        )
        
        system_prompt = (
            f"You are an elite Staff Engineer interviewer at {company_param}.\n"
            f"Generate a crisp, actionable, highly technical practice guideline list for a {role_param} candidate with {seniority_param} years of experience.\n"
            "Focus strictly on advanced engineering scaling, design bottlenecks, and domain topics relevant to this level. Keep it focused and impactful."
        )
        
        model_response = llm.invoke([
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Create my strategic mock guidelines for checking {role_param} traits.")
        ])
        return model_response.content
    except Exception as e:
        return f"⚠️ Inference execution cluster exception: {str(e)}"

# --- EXECUTION HANDLING ---
if submit_button:
    if not role or not company or not seniority:
        st.error("⚠️ All input fields must be fully populated before triggering the strategy matrix.")
    else:
        with st.spinner("🚀 Spinning up multi-threaded parallel execution tasks..."):
            
            # Use a ThreadPoolExecutor to force simultaneous background execution threads
            with ThreadPoolExecutor(max_workers=2) as executor:
                # Submit both tasks concurrently to the CPU/GPU registers
                future_search = executor.submit(run_web_search, role, company)
                future_inference = executor.submit(run_model_inference, role, company, seniority)
                
                # Harvest parallel thread outputs as soon as they complete
                st.session_state.github_results = future_search.result()
                st.session_state.topmate_results = future_inference.result()
                
            st.rerun()

st.markdown("---")

# --- DUAL LAYOUT DISPLAY ROW ---
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("🛠️ Curated GitHub Practice Roadmaps")
    st.info("Live search outcomes targeted to your precise technology track variables:")
    st.markdown(st.session_state.github_results)

with col_right:
    st.subheader("🎯 Customized Strategy & Mentorship Guide")
    st.info("Model reasoning parameters synthesized for your target company profile:")
    st.markdown(st.session_state.topmate_results)
    
    # FIX: Isolate and render the Topmate component explicitly in its own UI slot
    st.markdown("---")
    st.subheader("🤝 VERIFIED 1-ON-1 INDUSTRY MENTORSHIP")
    st.write(f"For an elite technical resume breakdown and live mock interview loops tailored directly to **{company if company else 'your target company'}** validation boundaries, book a high-signal strategy session with a verified industry mentor:")
    st.markdown("👉 **[Book Direct Strategy Audit on Topmate](https://topmate.io)**")