import streamlit as st
import time
from database import index_financial_document, retrieve_financial_context
from agent import agent_executor

st.set_page_config(page_title="Financial GenAI Analyzer", layout="wide")
st.title("Conversational Financial Statement Analyzer")

with st.sidebar:
    st.header("Document Ingestion Pipeline")
    company_name = st.text_input("Company Name", placeholder="e.g., MetaCorp")
    fiscal_year = st.text_input("Fiscal Year", placeholder="e.g., 2025")
    raw_document_text = st.text_area("Paste Financial Text Data")
    if st.button("Process & Index to ChromaDB"):
        if company_name and fiscal_year and raw_document_text:
            index_financial_document(raw_document_text, company_name, fiscal_year, source_page=1)
            st.success(f"Indexed data for {company_name}!")

st.subheader("Ask Your Financial Statements Questions")
if "messages" not in st.session_state: st.session_state.messages = []
for message in st.session_state.messages:
    with st.chat_message(message["role"]): st.markdown(message["content"])

if user_query := st.chat_input("Enter validation prompt details..."):
    with st.chat_message("user"): st.markdown(user_query)
    st.session_state.messages.append({"role": "user", "content": user_query})
    with st.chat_message("assistant"):
        retrieved_facts = retrieve_financial_context(user_query, company_name, fiscal_year)
        agent_response = agent_executor.invoke({"input": f"Context:\n{retrieved_facts}\nQuestion: {user_query}"})
        output_text = agent_response["output"]
        st.markdown(output_text)
        st.session_state.messages.append({"role": "assistant", "content": output_text})


if __name__ == "__main__":
    print("\n--- 🛠️ SEEDING DATA FOR EVALUATION ---")
    # ... your testing logic ...
    
    print("\n--- 📜 FINAL ACCREDITED EVALUATION RESPONSES ---")
    print(["final_analysis"])
    
    # 2. Add a short sleep delay as the very last line of the script
    print("\n⏳ Allowing background worker pools to flush cleanly...")
    time.sleep(2)
