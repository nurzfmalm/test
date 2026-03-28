# Backend

FastAPI backend for the Aegis Protocol hackathon MVP.

## Run
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn main:app --reload --port 8000

## Note
`solana_client.py` is intentionally scaffolded for hackathon speed.
For a live demo, either:
- call your Solana Playground client script manually, or
- replace scaffold methods with AnchorPy / solders integration.
