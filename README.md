# Fullstack AI Assistant (Gemini + FastAPI + React)

A small full-stack application that lets a user paste a message (or ask a question) and get:
- a short **summary**
- extracted **keywords**
- an **AI recommendation**
- a detected **priority** (low / medium / high)

The backend calls **Google Gemini** (if `GEMINI_API_KEY` is provided) and falls back to local recommendations if the key is missing.

---

## Architecture

- **Frontend**: React + Vite
  - UI + calls the backend at `POST /ask`
- **Backend**: FastAPI
  - `POST /ask` → analyzes text, builds a Gemini prompt, returns structured JSON

---

## Tech Stack

- Python: FastAPI
- LLM: `google-genai` (Gemini)
- Frontend: React, Vite

---

## Prerequisites

- Node.js (for the frontend)
- Python 3.10+ (for the backend)
- A Gemini API key (optional but recommended)

---

## Environment Variables

Create a `.env` file inside the `backend/` folder:

```bash
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-2.5-flash   # optional (default if not set)
```

> If `GEMINI_API_KEY` is not set, the backend returns a local fallback recommendation.

---

## Setup & Run

### 1) Backend (FastAPI)

```bash
cd backend
python -m venv venv
source venv/bin/activate

pip install -U pip
pip install fastapi uvicorn pydantic python-dotenv google-genai

uvicorn main:app --reload --port 8000
```

The backend health endpoint:
- `GET /` → `{"status": "Backend is running"}`

Ask endpoint:
- `POST /ask`

Request body:
```json
{ "question": "...your text..." }
```

Response example:
```json
{
  "question": "...",
  "summary": "...",
  "keywords": ["..."],
  "recommendation": "...",
  "priority": "low|medium|high"
}
```

### 2) Frontend (React + Vite)

In a new terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the URL printed by Vite (default: `http://localhost:5173`).

---

## Notes / Troubleshooting

### CORS errors
The backend is configured to allow calls from:
- `http://localhost:5173`
- `http://127.0.0.1:5173`

If you run Vite on a different port/host, update CORS in `backend/main.py`.

### Backend not reachable
Ensure the backend is running on port **8000** and the frontend is calling:
- `http://127.0.0.1:8000/ask`

---

## Project Structure

```
backend/
  main.py
  ai_service.py
  llm_service.py
  main_v1.py
frontend/
  src/
  package.json
```

---

## License

MIT

