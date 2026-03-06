import json
from pathlib import Path
from datetime import datetime

RAW_DIR = Path("data/raw")
CLEAN_DIR = Path("data/clean")
CLEAN_DIR.mkdir(parents=True, exist_ok=True)

# =========================
# Utils
# =========================

def parse_date(value):
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except Exception:
        return None


def deduplicate(items):
    seen = set()
    result = []
    for item in items:
        item_id = item.get("id")
        if item_id in seen:
            continue
        seen.add(item_id)
        result.append(item)
    return result


def drop_fully_null(records, keep_keys):
    cleaned = []
    for r in records:
        values = [
            v for k, v in r.items()
            if k not in keep_keys and v is not None
        ]
        if values:
            cleaned.append(r)
    return cleaned


def write_clean(name, data):
    with open(CLEAN_DIR / f"{name}_clean.json", "w", encoding="utf-8") as f:
        json.dump(data, f, default=str, indent=2)


# =========================
# Cleaners
# =========================

def clean_agents(data):
    cleaned = []
    for a in deduplicate(data):
        cleaned.append({
            "agent_id": a["id"],
            "name": a["name"].lower() if a.get("name") else None
        })
    return drop_fully_null(cleaned, keep_keys=["agent_id"])


def clean_maps(data):
    cleaned = []
    for m in deduplicate(data):
        cleaned.append({
            "map_id": m["id"],
            "name": m["name"].lower() if m.get("name") else None
        })
    return drop_fully_null(cleaned, keep_keys=["map_id"])


def clean_teams(data):
    cleaned = []
    for t in deduplicate(data):
        cleaned.append({
            "team_id": t["id"],
            "name": t["name"].lower() if t.get("name") else None,
            "acronym": t.get("acronym"),
            "region": t["location"].lower() if t.get("location") else None
        })
    return drop_fully_null(cleaned, keep_keys=["team_id"])


def clean_players(data):
    cleaned = []
    for p in deduplicate(data):
        nickname = p.get("nickname")
        name = p.get("name")
        display_name = nickname or name

        cleaned.append({
            "player_id": p["id"],
            "display_name": display_name.lower() if display_name else None,
            "nickname": nickname.lower() if nickname else None,
            "name": name.lower() if name else None,
            "firstname": p.get("first_name"),
            "lastname": p.get("last_name")
        })
    return drop_fully_null(cleaned, keep_keys=["player_id"])


def clean_series(data):
    cleaned = []
    for s in deduplicate(data):
        name = s.get("name")
        cleaned.append({
            "series_id": s["id"],
            "name": name.lower() if name else None,
            "year": s.get("year"),
            "season": s.get("season")
        })
    return drop_fully_null(cleaned, keep_keys=["series_id"])


def clean_tournaments(data):
    cleaned = []
    for t in deduplicate(data):
        name = t.get("name")
        cleaned.append({
            "tournament_id": t["id"],
            "name": name.lower() if name else None,
            "tier": t.get("tier"),
            "start_date": parse_date(t.get("begin_at")),
            "end_date": parse_date(t.get("end_at"))
        })
    return drop_fully_null(cleaned, keep_keys=["tournament_id"])


def clean_matches(data):
    cleaned = []
    for m in deduplicate(data):
        cleaned.append({
            "match_id": m["id"],
            "status": m.get("status"),
            "match_type": m.get("match_type"),
            "scheduled_at": parse_date(m.get("scheduled_at")),
            "begin_at": parse_date(m.get("begin_at")),
            "end_at": parse_date(m.get("end_at")),
            "tournament_id": m["tournament"]["id"] if m.get("tournament") else None,
            "series_id": m["serie"]["id"] if m.get("serie") else None
        })
    return drop_fully_null(cleaned, keep_keys=["match_id"])


# =========================
# Registry
# =========================

PIPELINES = {
    "agents": clean_agents,
    "maps": clean_maps,
    "teams": clean_teams,
    "players": clean_players,
    "series": clean_series,
    "tournaments": clean_tournaments,
    "matches": clean_matches,
}


# =========================
# Main
# =========================

def main():
    for name, cleaner in PIPELINES.items():
        raw_file = RAW_DIR / f"{name}.json"
        if not raw_file.exists():
            print(f"[SKIP] {name} (fichier absent)")
            continue

        with open(raw_file, encoding="utf-8") as f:
            raw_data = json.load(f)

        clean_data = cleaner(raw_data)
        write_clean(name, clean_data)

        print(f"[OK] {name}: {len(clean_data)} lignes nettoyées")


if __name__ == "__main__":
    main()
