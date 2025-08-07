# logic.py

from typing import List

def prepare_prompt(query: str, documents: List[str]) -> str:
    context = "\n\n".join(documents)
    prompt = f"""
You are a helpful AI assistant. Use the following context to answer the question.

Context:
{context}

Question:
{query}

Answer:"""
    return prompt.strip()
