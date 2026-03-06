import json
from client import PandaScoreClient
from endpoints import VALORANT_ENDPOINTS
from pathlib import Path

DATA_DIR = Path("")
DATA_DIR.mkdir(exist_ok=True)

def save_json(name, data):
    with open(DATA_DIR / f"{name}.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def main():
    client = PandaScoreClient()

    for name, endpoint in VALORANT_ENDPOINTS.items():
        print(f"[INFO] Récupération {name}...")
        data = client.get(endpoint)
        save_json(name, data)
        print(f"[OK] {len(data)} éléments sauvegardés")

if __name__ == "__main__":
    main()
