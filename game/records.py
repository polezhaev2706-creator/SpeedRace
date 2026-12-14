import json
from pathlib import Path
from datetime import datetime

RECORDS_FILE = Path("results/results.json")

def load_records():
    if not RECORDS_FILE.exists():
        return []
    try:
        return json.loads(RECORDS_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []

def save_result(player, score, difficulty):
    RECORDS_FILE.parent.mkdir(parents=True, exist_ok=True)
    records = load_records()
    records.append({
        "player": player,
        "date": datetime.now().isoformat(timespec="seconds"),
        "difficulty": difficulty,
        "score": int(score)
    })
    records.sort(key=lambda item: item["score"], reverse=True)
    records = records[:10]
    RECORDS_FILE.write_text(json.dumps(records, ensure_ascii=False, indent=4), encoding="utf-8")
    return records
