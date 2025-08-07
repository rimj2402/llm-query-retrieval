# retrieval.py

from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
from typing import List

def retrieve_documents(query: str, index_path: str = "faiss_index", k: int = 5) -> List[str]:
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectorstore = FAISS.load_local(index_path, embeddings)

    results = vectorstore.similarity_search(query, k=k)
    return [doc.page_content for doc in results]
