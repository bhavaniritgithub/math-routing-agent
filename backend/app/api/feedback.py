import json
from pathlib import Path
STORAGE = Path(__file__).resolve().parents[1] / 'feedback_store.json'

def store_feedback(payload: dict):
    data = []
    if STORAGE.exists():
        try:
            data = json.loads(STORAGE.read_text(encoding='utf-8'))
        except:
            data = []
    data.append(payload)
    STORAGE.write_text(json.dumps(data, indent=2), encoding='utf-8')
