# Autonomous Cybersecurity Threat Triage and Control Validation Agent

An intelligent, stateful Multi-Agent system powered by **LangGraph** and **Large Language Models (LLMs)** designed to automate Security Operations Center (SOC) workflows. The agent ingests raw security logs, triages threat severity, maps anomalous actions to the **MITRE ATT&CK Framework**, and validates whether compensating endpoint controls (EDR/SIEM) would successfully mitigate the attack vector.

---

## 🛠️ System Architecture & Workflow

The system is architected as an **Agentic Finite State Machine (FSM)**. Unlike traditional deterministic automation scripts, this framework allows agents to share memory context through a centralized runtime state graph.


[ Raw Log Ingestion ]│▼┌──────────────────────────────────────┐│        Node 1: Triage Agent          ││ ──────────────────────────────────── ││ - Identifies Attack Vector           ││ - Maps to MITRE ATT&CK Framework     ││ - Computes Initial Severity Matrix   │└──────────────────┬───────────────────┘││ (Passes Extended Context State)▼┌──────────────────────────────────────┐│      Node 2: Validation Agent        ││ ──────────────────────────────────── ││ - Assesses Endpoint Control Gaps    ││ - Simulates EDR Block Capability     ││ - Outputs Posture Gap Report         │└──────────────────┬───────────────────┘│▼[ END ]
---

## 🚀 Core Features

* **Stateful Multi-Agent Orchestration:** Implemented using **LangGraph** to maintain dynamic execution history (`AgentState`) across decoupled operational steps.
* **Contextual Threat Intelligence Parsing:** Translates unstructured and obfuscated logs (such as Base64 encoded PowerShell commands) into readable tactical patterns.
* **MITRE ATT&CK Mapping:** Automatically categorizes adversary behavior into standardized Enterprise tactics and techniques (e.g., *T1059.001 - Command and Scripting Interpreter: PowerShell*).
* **Automated Control Gap Identification:** Cross-references threat behaviors against active defensive controls to identify misconfigurations or holes in endpoint protection.

---

## 📋 Prerequisites & Requirements

Ensure you have the following installed on your system:
* **Python:** Version `3.10` or higher
* **IDE:** VS Code with the official Python Extension installed
* **API Key:** A valid OpenAI Platform API Access Token

---

## 🔧 Detailed Installation Steps

Follow these sequential steps in your VS Code integrated terminal (`Ctrl + ~` or `Cmd + ~` on Mac) to properly isolate your environment and initialize dependencies.

### 1. Open Project Directory
Navigate into your designated development folder where your project files live:
```bash
cd /Users/umamac/Documents/cybersecurity/
```

### 2. Isolate Environment via Virtual Environment
Create a clean Python virtual environment wrapper to avoid library or system-level package dependency conflicts:
```bash
# Create the environment directory named .venv
python -m venv .venv
```

### 3. Activate the Virtual Environment
Activate the newly created virtual environment so your terminal uses the isolated environment's Python installer:
* **For macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```
* **For Windows (Command Prompt):**
  ```cmd
  .venv\Scripts\activate.bat
  ```
* **For Windows (PowerShell):**
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
*(You should now see `(.venv)` displayed at the far left side of your terminal line).*

### 4. Install Framework Dependencies
Install the required agent graph frameworks, OpenAI interface kits, and environmental variables management libraries:
```bash
pip install -U langgraph langchain langchain-openai python-dotenv
```

### 5. Configure Environmental API Credentials
Create a `.env` file in the root directory of your project folder:
```bash
touch .env
```
Open the newly created `.env` file using VS Code and define your secure credentials directly:
```text
OPENAI_API_KEY=sk-proj-YOUR_ACTUAL_SECRET_API_KEY_HERE
```
*(Note: Ensure there are no quotation marks or spaces before or after your key string. Never hardcode or push your raw production API keys to public repositories like GitHub).*

---

## 🏃 Run Instructions

To launch the automated agent framework and run the security triage simulation pipeline, execute the primary runtime module from your terminal:

```bash
python src/agent.py
```

### Expected Output Signature
Upon running, you will observe the state graph executing sequentially as it passes context between the nodes:

```text
--- Starting Automated Cybersecurity Agent ---

[TRIAGE COMPLETED]
  triage_results: ### Tasks:
1. **Attack Vector:** Execution via Windows Process Creation (EventID 4688).
2. **MITRE ATT&CK mapping:** T1059.001 (Command and Scripting Interpreter: PowerShell).
3. **Severity:** CRITICAL due to obfuscation (-EncodedCommand).
  is_critical: True
----------------------------------------
[VALIDATE COMPLETED]
  validation_status: ### Control Validation Report:
- **Status:** GAPS FOUND.
- **Analysis:** While standard EDR lines flag powershell.exe execution, the payload is heavily obfuscated. Without specialized AMSI (AmsiScanBuffer) deep packet inspection, raw Base64 blocks bypass generic signature definitions. 
----------------------------------------
```

---

## 🛠️ Troubleshooting

* **Error: ModuleNotFoundError: No module named 'dotenv'**
  * *Fix:* Your virtual environment is likely not activated, or you didn't execute the installation within the active terminal session. Run `source .venv/bin/activate` and reinstall using `pip install python-dotenv`.
* **Error: Missing credentials**
  * *Fix:* The script cannot locate your API key. Check that your `.env` file is exactly named `.env` (not `.env.txt`) and is residing in the exact root workspace folder you have open inside VS Code.
* **Error: NameError: name 'node_nameupper' is not defined**
  * *Fix:* Ensure your script string formatting uses the appropriate dot syntax: `print(f"[{node_name.upper()} COMPLETED]")`.

---

## 🎓 Capstone Academic Significance

This project directly demonstrates software engineering competence in several technical domains required for modern AI and Cloud infrastructure academic tracks:
1. **Artificial Intelligence Orchestration:** Replaces rigid, conditional parsing code blocks (`if/else`) with deterministic, agentic decision loops capable of naturally decoding edge-case network anomalies.
2. **Defensive Posture Verification:** Upgrades outdated point-in-time penetration tests into automated, ongoing, evidence-based security posture metrics.
3. **State Integrity Management:** Employs strict, strongly typed state schema layouts (`AgentState`) preventing agent drift and keeping memory consumption tightly scoped.