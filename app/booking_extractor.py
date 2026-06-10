from openai import OpenAI
import json
import os
from dotenv import load_dotenv
load_dotenv()
GROQ_API_KEY=os.getenv("GROQ_API_KEY")
client=OpenAI(api_key=GROQ_API_KEY,
              base_url="https://api.groq.com/openai/v1")



def extract_booking_info(text):
    prompt = f"""Extract interview booking details from this message. Return ONLY valid JSON.

Message: "{text}"

Required JSON format:
{{"is_booking": true, "name": "person name", "email": "email@example.com", "date": "2026-06-15", "time": "15:00"}}

If NO booking intent, return:
{{"is_booking": false}}

Do NOT add any other text. Return ONLY the JSON."""
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0  # Add this for consistent results
    )
    
    result = response.choices[0].message.content
    
    try:
        # Clean up if LLM adds markdown
        if result.startswith("```json"):
            result = result.replace("```json", "").replace("```", "")
        if result.startswith("```"):
            result = result.replace("```", "")
        
        return json.loads(result.strip())
    except:
        return {"is_booking": False}