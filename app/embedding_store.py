# embedding_store.py

from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.docstore.document import Document
from typing import List
import os

# Initialize HuggingFace embeddings
def get_embeddings():
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
    return HuggingFaceEmbeddings(model_name=model_name)

# Create FAISS vectorstore from documents
def create_vectorstore(docs: List[Document], save_path: str = "faiss_index"):
    embeddings = get_embeddings()
    vectorstore = FAISS.from_documents(docs, embeddings)
    vectorstore.save_local(save_path)
    return vectorstore

# Load existing FAISS vectorstore
def load_vectorstore(load_path: str = "faiss_index"):
    embeddings = get_embeddings()
    return FAISS.load_local(load_path, embeddings)
