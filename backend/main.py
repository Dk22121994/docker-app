import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI

app = FastAPI(title="First-Cut LLM API")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class ChatRequest(BaseModel):
    messages: list[dict]
    system_prompt: str = "You are a helpful, concise AI assistant."
    temperature: float = 0.7


@app.post("/chat")
def chat(req: ChatRequest):
    try:
        full_messages = [{"role": "system", "content": req.system_prompt}] + req.messages
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=full_messages,
            temperature=req.temperature,
        )
        return {"reply": response.choices[0].message.content}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
