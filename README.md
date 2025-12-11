# MLB Project

Monorepo with a Python backend and a React frontend.

## Structure
- `backend/` – Flask API, CSV data in `backend/data/`
- `frontend/` – React + Tailwind UI

## Dev Quickstart

### Backend
cd backend
python -m venv .venv
..venv\Scripts\activate
pip install -r requirements.txt
python main.py

API at http://127.0.0.1:5000
shell
Copy code

### Frontend
cd frontend
npm install
npm start

App at http://localhost:3000
markdown
Copy code

## Deploy
- Frontend: Vercel (recommended) or GitHub Pages
- Backend: Render/Fly.io/Railway (Flask/FastAPI)
