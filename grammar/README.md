# Grammar Checker

A simple full-stack grammar checking app with a FastAPI backend and a vanilla JavaScript frontend.

## Structure

- backend: FastAPI API and Gemini integration
- frontend: simple HTML/CSS/JS client
- screenshots: placeholder folder for screenshots

## Run locally

### Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend

Open [frontend/index.html](frontend/index.html) in a browser, or serve the folder with any static server.

> Replace the Gemini API key in backend/.env before running the checker.
