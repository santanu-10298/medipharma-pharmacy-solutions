# Medi Pharma (`raydevops.store`)

Full-stack pharmacy inventory & expiry-tracking showcase built with **FastAPI** (backend) and **HTML + Tailwind CSS + Vanilla JS** (frontend).

## Run Locally

### 1. Start the Backend (FastAPI)
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000


### API docs will be available at http://localhost:8000/docs.

2. Open the Frontend
Open frontend/index.html in your browser (or serve it with python3 -m http.server 3000 inside frontend/).

API Endpoints
GET /api/health — Service health check

GET /api/medicines?search=&status= — List & filter medicines

POST /api/medicines — Add a new medicine batch

DELETE /api/medicines/{id} — Delete a batch

POST /api/leads — Capture login/signup requests 
