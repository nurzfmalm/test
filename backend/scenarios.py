import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / "demo_data"


def load_scenario(name: str) -> dict:
    path = BASE / f"{name}.json"
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
