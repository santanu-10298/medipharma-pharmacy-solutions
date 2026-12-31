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
