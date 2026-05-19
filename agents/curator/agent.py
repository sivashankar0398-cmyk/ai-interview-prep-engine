import os
from dotenv import load_dotenv
from tavily import TavilyClient # Native web search client
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, AIMessage
from state import InterviewCoachState
from agents.curator.prompts import CURATOR_SYSTEM_PROMPT

load_dotenv()

def curator_node(state: InterviewCoachState) -> dict:
    logs = state.get("agent_logs", []) or []
    logs.append("📈 **Resource Curator Agent** initiated...")
    
    # 1. Initialize the Tavily Web Search Client
    tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    
    role = state.get("target_role", "Software Engineer")
    company = state.get("target_company", "Meta")
    
    # 2. Formulate a hyper-targeted search vector query
    search_query = f"site:github.com {role} {company} interview preparation resources practice roadmap"
    logs.append(f"🔍 Executing live web search query: `{search_query}`")
    
    try:
        # Execute the real-time search loop
        search_result = tavily.search(query=search_query, max_results=3, include_answer=False)
        
        # Format the incoming web results into clean markdown links
        web_links = []
        for res in search_result.get("results", []):
            web_links.append(f"• [{res['title']}]({res['url']}) - *{res['snippet'][:120]}...*")
        links_text = "\n".join(web_links)
        logs.append("✅ Live search data fetched successfully.")
    except Exception as e:
        logs.append(f"⚠️ Search error: {str(e)}. Falling back to global vectors.")
        links_text = "• [GitHub Tech Interview Handbook](https://github.com/yangshun/tech-interview-handbook)"

    # 3. Pull core evaluation feedback from your local fine-tuned Qwen model
    llm = ChatOpenAI(
        base_url=os.getenv("VLLM_API_BASE_URL"),
        api_key=os.getenv("VLLM_API_KEY"),
        model=os.getenv("VLLM_MODEL_NAME"),
        temperature=0.2
    )
    
    base_report = llm.invoke([SystemMessage(content=CURATOR_SYSTEM_PROMPT)] + list(state["messages"]))
    
    # 4. Construct the final dynamically hydrated UI card response
    final_output = (
        f"{base_report.content}\n\n"
        f"### 📂 LIVE-SEARCHED GITHUB PRACTICE CODE REPOSITORIES\n"
        f"The following links were fetched in real-time based on your specific target profile:\n\n"
        f"{links_text}\n\n"
        f"### 🎯 HIGH-SIGNAL MENTORSHIP AUDIT\n"
        f"For a comprehensive resume teardown and high-signal live mock loops with verified industry staff engineers, "
        f"leverage top-tier mentors directly on Topmate: 👉 [Book Strategy Audit Session on Topmate](https://topmate.io)"
    )
    
    return {
        "messages": [AIMessage(content=final_output)],
        "current_turn": 4,
        "agent_logs": logs
    }