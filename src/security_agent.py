import os
from typing import TypedDict, List
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from mitreattack.stix20 import MitreAttackData # Requires enterprise-attack.json

load_dotenv()

# --- 1. Define State ---
class AgentState(TypedDict):
    alert: str
    triage_report: str
    validation_status: str
    mitre_info: str

# --- 2. Define Tools/Nodes ---
def triage_node(state: AgentState):
    llm = ChatOpenAI(api_key="YOUR_API_KEY", model="gpt-4o")
    prompt = f"Triage this alert and identify the MITRE Technique ID: {state['alert']}"
    response = llm.invoke(prompt)
    return {"triage_report": response.content}

def validation_node(state: AgentState):
    # Simulated validation: Look up technique in MITRE dataset
    # In a real project, use: mitre_attack_data = MitreAttackData("enterprise-attack.json")
    if "T1059" in state['triage_report']:
        info = "Technique T1059 (Command/Scripting Interpreter) is active in this environment."
    else:
        info = "Technique not found in active validation scan."
    return {"mitre_info": info, "validation_status": "Completed"}

# --- 3. Build Graph ---
workflow = StateGraph(AgentState)

workflow.add_node("triage", triage_node)
workflow.add_node("validate", validation_node)

workflow.set_entry_point("triage")
workflow.add_edge("triage", "validate")
workflow.add_edge("validate", END)

app = workflow.compile()

# --- 4. Run Agent ---
if __name__ == "__main__":
    sample_alert = "Detected suspicious PowerShell activity from IP 192.168.1.50 attempting to run base64 encoded scripts."
    inputs = {"alert": sample_alert}
    for output in app.stream(inputs):
        for key, value in output.items():
            print(f"--- Node {key} ---")
            print(value)
