from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()
GROQ_API_KEY=os.getenv("GROQ_API_KEY")
from app.rag_engine import retrieve_context
from app.redis_service import (save_message,get_chat_history)

client=OpenAI(api_key=GROQ_API_KEY,
              base_url="https://api.groq.com/openai/v1")

def chat(session_id,question):
    history=get_chat_history(session_id)
    context=retrieve_context(question)

    history_text=""
    for msg in history:
        history_text+=(f"{msg['role']}:" f"{msg['content']}\n")

    prompt=f"""You are a helpful assistant.
    Previous Conversation:{history_text}
    Document Context:{context}
    Current User Question:{question}
    Answer naturally using:
    1.Previous conversation
    2.Retrieved context"""

    response=client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role":"user","content":prompt}]

    )
    answer=(response.choices[0].message.content)
    save_message(session_id,"user",question)
    save_message(session_id,"assistant",answer)
    return answer