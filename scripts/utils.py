import os
from datetime import datetime

def ensure_dir_exists(path: str):
    """Create the directory if it doesn’t exist."""
    os.makedirs(path, exist_ok=True)

def get_timestamp():
    """Return current timestamp as a string."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")

def save_json(data, path):
    import json
    today = datetime.date.today()
    with open(f"{path}_{today}.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)