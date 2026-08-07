# SmartOps Backend

FastAPI backend powering the SmartOps DevOps monitoring dashboard, with AI-powered code review using Groq's Llama model.

## Live URL
https://smartops-backend-og6l.onrender.com

## Frontend Repo
https://github.com/161606/Smartops-frontend

## Tech Stack
- FastAPI
- Pydantic (data validation)
- Groq API (Llama 3.3 70B for AI code review)
- Deployed on Render

## Endpoints
- `GET /` — health check
- `GET /stats` — dashboard stats
- `GET /builds` — recent build history
- `POST /review` — AI code review (send `{"code": "..."}`, returns bugs/security/suggestions)

## Setup
1. Clone the repo
2. `pip install -r requirements.txt`
3. Add a `.env` file with `GROQ_API_KEY=your_key_here`
4. `uvicorn main:app --reload`
