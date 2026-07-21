import os
from typing import TypedDict
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

# 1. Load environment variables
load_dotenv()

# --- IMPORTANT EXPOSED KEY PROTECTION ---
# If your .env file is failing, we force the standard environment variable 
# globally here so ALL LangChain components see it automatically.
# REPLACE THE JUNK STRING BELOW WITH YOUR NEW GENERATED API KEY
os.environ["OPENAI_API_KEY"] = "YOUR_API_KEY"

# 2. Define the shared State for the graph
class AgentState(TypedDict):
    """Tracks state across triage and validation phases."""
    alert_raw: str
    triage_results: str
    validation_status: str
    is_critical: bool

# 3. Define the Triage Agent Node
def triage_agent(state: AgentState):
    """Analyzes raw logs, detects threats, maps to MITRE ATT&CK."""
    # Picks up the environment variable automatically
    llm = ChatOpenAI(model="gpt-4o", temperature=0)
    
    prompt = f"""
    You are a Tier 1 SOC Analyst. Analyze this raw security alert:
    {state['alert_raw']}
    
    Tasks:
    1. Identify the likely Attack Vector.
    2. Map to a specific MITRE ATT&CK technique (e.g., T1059).
    3. Determine if the threat level is 'CRITICAL'.
    """
    
    response = llm.invoke([HumanMessage(content=prompt)])
    is_critical = "CRITICAL" in response.content.upper()
    
    return {
        "triage_results": response.content,
        "is_critical": is_critical
    }

# 4. Define the Control Validation Agent Node
def validation_agent(state: AgentState):
    """Simulates checking security controls based on triaged findings."""
    # FIXED: Picks up the global environment variable automatically now
    llm = ChatOpenAI(model="gpt-4o", temperature=0)
    
    prompt = f"""
    Based on these triage findings: {state['triage_results']}
    
    Task: Evaluate if our standard EDR (Endpoint Detection and Response) 
    policies would typically block this technique. 
    Report 'SECURE' if defenses exist, or 'GAPS FOUND' if they do not.
    """
    
    response = llm.invoke([HumanMessage(content=prompt)])
    return {"validation_status": response.content}

# 5. Define the Orchestration Logic (Graph)
workflow = StateGraph(AgentState)

# Add nodes to the graph
workflow.add_node("triage", triage_agent)
workflow.add_node("validate", validation_agent)

# Define transitions
workflow.set_entry_point("triage")
workflow.add_edge("triage", "validate")
workflow.add_edge("validate", END)

# Compile the final agentic application
app = workflow.compile()

# --- Execution Example ---
if __name__ == "__main__":
    raw_log = "EventID: 4688, Process: powershell.exe, Command: -EncodedCommand BASE64_Junk_Data, Source: 10.0.0.5"
    initial_state = {"alert_raw": raw_log}
    
    print("--- Starting Automated Cybersecurity Agent ---\n")
    
    # Process graph pipeline execution
    for output in app.stream(initial_state):
        for node_name, result in output.items():
            print(f"[{node_name.upper()} COMPLETED]")
            for key, val in result.items():
                print(f"  {key}: {val}")
            print("-" * 40)
