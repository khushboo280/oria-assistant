# this file is for communicating with the AI engine and get responses from it

from groq import Groq
from config import  GROQ_API_KEY  , GROQ_MODEL

def get_ai_response(conversation_history):
   
    client = Groq(api_key=GROQ_API_KEY)
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=conversation_history
    )
    return response.choices[0].message.content
