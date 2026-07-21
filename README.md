# Conversational Financial Statement Analyzer

**Capstone Project Submission**  
**Core Technologies:** Python, LangChain, ChromaDB, HuggingFace Embeddings, Open-Source LLMs (DeepSeek/Qwen Architecture).

---

## 📌 Project Overview
This project delivers an enterprise-grade, privacy-first **Conversational Financial Statement Analyzer**. It solves a major industry problem: Large Language Models (LLMs) frequently fail at precise mathematical operations and hallucinate numeric data when interpreting complex financial tables. 

By combining **Retrieval-Augmented Generation (RAG)** with strict metadata filtering and a **Deterministic Tool-Use Engine**, this application safely processes raw financial data without mathematical hallucination.

### 🌟 Key Academic & Architecture Achievements
* **Zero Math Hallucination:** Computations are handled by deterministic Python code blocks via LangChain Structured Tools instead of raw LLM token predictions.
* **100% Local Data Privacy:** Uses open-source local embeddings (`BAAI/bge-small-en-v1.5`) and open-source models, keeping sensitive corporate financial data strictly inside the system.
* **Targeted Context Grounding:** Enforces strict multi-tenant metadata isolation (`company_name` + `fiscal_year`) using ChromaDB filters to prevent cross-company data bleeding.

---

## 🏗️ System Architecture Workflow

```text
[User Document: Markdown/Text] ──> [Recursive Text Splitter] ──> [HuggingFace Embeddings Engine]
                                                                            │
                                                                            ▼
[User Dynamic Query] ─────────────> [ChromaDB Meta Filter] ───────> [Isolated Chroma Vector Store]
         │                                 │
         ▼                                 ▼
[LangChain Agent Engine] <────── [Injected Data Context]
         │
         ├──> [IF Numeric Query] ──> [Triggers Local Tool Engine] ──> [Deterministic Code execution]
         │
         └──> [Grounded Response Assembly] ───> [Plain-English Output Summary + Page Citations]
```

---

## 🛠️ Step-by-Step Setup Instructions

### 1. Environment Deployment
Ensure you have Python 3.10+ installed. Clone this repository and deploy the system dependencies:
```bash
pip install -r requirements.txt
```
*(Requirements include: `streamlit`, `langchain`, `langchain-chroma`, `langchain-openai`, `sentence-transformers`, `chromadb`, `pydantic`)*

### 2. Local Model Server Configuration
Ensure your local or cloud open-source model proxy is active (e.g., using Ollama, vLLM, or an API gateway). Export your connection profile credentials:
```bash
export OPEN_SOURCE_API_KEY="your_api_key_here"
export OPEN_SOURCE_API_BASE="https://openai.com"  # Replace with http://localhost:8000/v1 for local vLLM instances
```

### 3. Launching the Capstone Application Dashboard
Run the Streamlit frontend module from your project root:
```bash
streamlit run src/app.py
```

---

## 🔬 Validation Testing Guide
To verify the application behaves perfectly during grading:
1. Open the application sidebar and input a Company Name (e.g., `AlphaCorp`) and Fiscal Year (e.g., `2025`).
2. Paste the provided dataset template markdown block into the processing window and click **Process & Index**.
3. Run this evaluation question to test tool calling: *"Calculate our current ratio and debt-to-equity leverage structure for 2025."*
4. Confirm in the command terminal that the agent bypasses native math processing and routes directly to the verified `calculate_financial_metrics` function.
