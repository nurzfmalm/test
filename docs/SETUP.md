# Quick Setup

## 1. Backend
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn main:app --reload --port 8000

## 2. Frontend
cd frontend
npm install
npm run dev

Open:
http://localhost:3000

## 3. Demo order
1. Execute Stress
2. See mode switch to Defensive
3. Execute Blocked immediately
4. See cooldown BLOCK
5. Pause Vault
6. Execute Calm
7. See BLOCK because paused
8. Unpause Vault
9. Execute Calm later

## 4. Real Solana integration
Right now backend uses a mock Solana client to save SOL and speed up testing.

For final live demo:
- deploy contract once on Solana Playground
- replace `backend/solana_client.py` with real calls
- keep frontend unchanged
