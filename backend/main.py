"""Optional AI backend for the Tryon website. Host it on Render/Railway (NOT on GitHub Pages)."""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from openai import OpenAI
import os

app = FastAPI(title="Tryon Technologies AI API", version="2.0.0")
origins = [x.strip() for x in os.getenv("ALLOWED_ORIGINS", "*").split(",") if x.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins or ["*"], allow_credentials=False,
                   allow_methods=["GET", "POST"], allow_headers=["Content-Type"])

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=1200)
    lang: str = Field(default="en", max_length=8)

SYSTEM_PROMPT = """You are the website assistant for Tryon Technologies Pvt. Ltd.
Help visitors with: business websites and software, AI automation, CCTV/IP cameras/NVR,
networking/LAN/Wi-Fi/switches, intrusion detection, access control, fire alarm, cloud and IT support.
Be concise and practical. Do not invent product models, prices, certifications, client names,
results, warranties, response times or specifications; say the Tryon team must verify them.
Never ask for passwords, OTPs or card data. For quotations direct people to tryontechindia@gmail.com.
Reply in the visitor's language (language code given below)."""

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.post("/api/chat")
def chat(body: ChatRequest):
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        raise HTTPException(503, "AI is not configured. Set OPENAI_API_KEY on the server.")
    try:
        r = OpenAI(api_key=key).responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
            instructions=SYSTEM_PROMPT + f"\nLanguage code: {body.lang}",
            input=body.message)
        return {"reply": r.output_text}
    except Exception:
        raise HTTPException(502, "AI service is temporarily unavailable.")
