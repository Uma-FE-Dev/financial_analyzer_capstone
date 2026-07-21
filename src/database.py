import os
from langchain_chroma import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

embedding_model = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")
CHROMA_DB_DIR = "./chroma_financial_db"

vector_store = Chroma(
    collection_name="company_financials",
    embedding_function=embedding_model,
    persist_directory=CHROMA_DB_DIR
)

def index_financial_document(raw_text: str, company: str, fiscal_year: str, source_page: int):
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=150, separators=["\n\n", "\n", " ", ""])
    chunks = text_splitter.split_text(raw_text)
    documents = [
        Document(page_content=chunk, metadata={"company": company.upper().strip(), "fiscal_year": str(fiscal_year), "source": f"Page_{source_page}"})
        for chunk in chunks
    ]
    vector_store.add_documents(documents)

def retrieve_financial_context(user_query: str, company_target: str, year_target: str) -> str:
    metadata_filter = {"$and": [{"company": company_target.upper().strip()}, {"fiscal_year": str(year_target)}]}
    retrieved_docs = vector_store.similarity_search(user_query, k=4, filter=metadata_filter)
    formatted_context = ""
    for idx, doc in enumerate(retrieved_docs):
        formatted_context += f"\n--- Context Block {idx+1} [Source: {doc.metadata['source']}] ---\n{doc.page_content}\n"
    return formatted_context
