from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

class CodeReview(BaseModel):
    code: str

@app.get("/")
def home():
    return {"message": "SmartOps API is running!"}

@app.get("/stats")
def get_stats():
    return {
        "total_builds": 24,
        "success_rate": 87,
        "ai_reviews": 12,
        "failed_builds": 3,
        "avg_deploy_time": "2m 34s"
    }

@app.get("/builds")
def get_builds():
    return [
        {"id": 1, "name": "smartops-frontend", "status": "success", "time": "2m 12s", "commit": "Added dashboard UI"},
        {"id": 2, "name": "smartops-backend", "status": "success", "time": "1m 45s", "commit": "Added API endpoints"},
        {"id": 3, "name": "smartops-frontend", "status": "failed", "time": "0m 53s", "commit": "Fixed navbar bug"},
        {"id": 4, "name": "smartops-backend", "status": "success", "time": "2m 01s", "commit": "Added CORS support"},
    ]

@app.post("/review")
def review_code(request: CodeReview):
    from groq import Groq
    client = Groq(api_key=GROQ_API_KEY)
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are an expert code reviewer. Review the code and give: 1) Bugs found 2) Security issues 3) Suggestions to improve. Keep it short and clear."
            },
            {
                "role": "user",
                "content": f"Review this code:\n\n{request.code}"
            }
        ]
    )
    return {"review": response.choices[0].message.content}  
