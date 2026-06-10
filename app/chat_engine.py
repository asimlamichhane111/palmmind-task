from openai import OpenAI
import os
from dotenv import load_dotenv
from app.rag_engine import retrieve_context
load_dotenv()
GROQ_API_KEY=os.getenv("GROQ_API_KEY")
client=OpenAI(api_key=GROQ_API_KEY,
              base_url="https://api.groq.com/openai/v1")

def answer_question(question):
    context=retrieve_context(question)
    prompt=f"""
    You are helpful assistant.
    Answer Only using the context below.
    If you don't know the answer, say I dont know
    
    Context:{context}
    Question:{question}"""

    response=client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role":"user","content":prompt}]
    )
    return response.choices[0].message.content