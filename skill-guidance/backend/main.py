print("🚀 RUNNING GROQ AI BACKEND 🚀")
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import os
from groq import Groq

# --------------------------------------------------
# Load .env safely (absolute path)
# --------------------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
env_path = os.path.join(BASE_DIR, ".env")
print(f"📂 Looking for .env at: {env_path}")
load_dotenv(env_path)
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
print(f"🔑 API Key loaded: {GROQ_API_KEY[:20] if GROQ_API_KEY else 'NOT FOUND'}...")

if not GROQ_API_KEY:
    raise RuntimeError("❌ GROQ_API_KEY not found in .env")

client = Groq(api_key=GROQ_API_KEY)

# --------------------------------------------------
# FastAPI app
# --------------------------------------------------
app = FastAPI(title="Personalized Skill Guidance API")

# CORS (required for frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --------------------------------------------------
# Request model
# --------------------------------------------------
class UserInput(BaseModel):
    interest: str
    level: str
    goal: str

# --------------------------------------------------
# Health check (IMPORTANT)
# --------------------------------------------------
@app.get("/")
def health():
    return {"status": "Backend running successfully"}

# --------------------------------------------------
# AI endpoint
# --------------------------------------------------
@app.post("/ai-guidance")
def ai_guidance(data: UserInput):
    prompt = f"""You are an AI career mentor.
User details:
- Interest: {data.interest}
- Skill level: {data.level}
- Career goal: {data.goal}

Respond in this format ONLY:

Why this career fits:
(2–3 concise lines)

Recommendations:
1. ...
2. ...
3. ...
"""
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.6,
            max_tokens=500  # ADDED: This is important!
        )
        return {
            "success": True,
            "advice": response.choices[0].message.content.strip(),
            "model": "Groq LLaMA 3.1"
        }
    except Exception as e:
        print(f"❌ Error: {str(e)}")  # Debug logging
        return {
            "success": False,
            "error": str(e)
        }