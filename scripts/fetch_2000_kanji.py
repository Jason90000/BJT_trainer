#!/usr/bin/env python3
"""
Fetches the open-source Joyo/JLPT Kanji dataset (2,100+ kanji)
and outputs it in the exact format used by BJT Part 3 & JLPT Trainer.

Usage:
    python3 scripts/fetch_2000_kanji.py
"""
import json
import urllib.request
from pathlib import Path

SOURCE_URLS = [
    "https://raw.githubusercontent.com/davidluzgouveia/kanji-data/master/kanji-jouyou.json",
    "https://raw.githubusercontent.com/davidluzgouveia/kanji-data/master/kanji.json",
]
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "kanji.json"

LEVEL_MAP = {
    4: "N5",
    3: "N4",
    2: "N3",
    1: "N2",
}


def main():
    raw = None
    for url in SOURCE_URLS:
        try:
            print(f"Downloading Joyo Kanji dataset from {url} ...")
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = json.loads(resp.read().decode("utf-8"))
            break
        except Exception as e:
            print(f"Failed ({e}), trying next URL...")

    if raw is None:
        raise RuntimeError("Could not download kanji dataset from any source URL.")

    # Preserve existing custom/business entries if data/kanji.json already exists
    existing = []
    seen_kanji = set()
    if OUT_PATH.exists():
        try:
            existing = json.loads(OUT_PATH.read_text(encoding="utf-8"))
            seen_kanji = {item.get("kanji") for item in existing}
            print(f"Kept {len(existing)} existing custom entries.")
        except Exception as e:
            print(f"Could not read existing kanji.json ({e}), starting fresh.")

    results = list(existing)
    added = 0

    for char, info in raw.items():
        if char in seen_kanji:
            continue

        jlpt_new = info.get("jlpt_new")
        if jlpt_new == 5:
            level = "N4"  # Map N5 into N4 tab so it shows up in the trainer
        elif jlpt_new == 4:
            level = "N4"
        elif jlpt_new == 3:
            level = "N3"
        elif jlpt_new == 2:
            level = "N2"
        else:
            level = "N1"

        on = info.get("readings_on") or []
        kun = info.get("readings_kun") or []
        reading_parts = on[:2] + kun[:2]
        reading = " / ".join(reading_parts) if reading_parts else ""

        meanings = info.get("meanings") or []
        meaning = ", ".join(meanings[:3]) if meanings else "—"

        results.append({
            "id": f"k_joyo_{ord(char)}",
            "level": level,
            "tag": "Joyo",
            "kanji": char,
            "reading": reading,
            "meaning": meaning,
            "example": "",
            "exampleEn": "",
        })
        added += 1

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Done! Added {added} kanji. Total entries in {OUT_PATH}: {len(results)}")


if __name__ == "__main__":
    main()
