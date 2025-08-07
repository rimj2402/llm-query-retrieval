import openai
from openai import OpenAI
from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Use the new OpenAI client interface
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = FastAPI()

class AskRequest(BaseModel):
    question: str
    context: str

@app.post("/ask")
async def ask(request: AskRequest):
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",  # or gpt-4
            messages=[
                {"role": "system", "content": "You are a helpful assistant. Use the context to answer the question."},
                {"role": "user", "content": f"Context: {request.context}\n\nQuestion: {request.question}"}
            ],
            temperature=0.7
        )
        return {"response": response.choices[0].message.content.strip()}
    
    except Exception as e:
        return {"error": str(e)}
