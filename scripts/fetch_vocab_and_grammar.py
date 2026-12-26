#!/usr/bin/env python3
"""
Fetches open-source JLPT N5-N1 Vocabulary and builds an expanded
data/vocab.json and data/grammar.json for BJT Part 3 & JLPT Trainer.
"""
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOCAB_OUT = ROOT / "data" / "vocab.json"
GRAMMAR_OUT = ROOT / "data" / "grammar.json"

VOCAB_URLS = [
    ("N4", "https://raw.githubusercontent.com/jamsinclair/open-anki-jlpt-decks/main/src/n5.csv"),
    ("N4", "https://raw.githubusercontent.com/jamsinclair/open-anki-jlpt-decks/main/src/n4.csv"),
    ("N3", "https://raw.githubusercontent.com/jamsinclair/open-anki-jlpt-decks/main/src/n3.csv"),
    ("N2", "https://raw.githubusercontent.com/jamsinclair/open-anki-jlpt-decks/main/src/n2.csv"),
    ("N1", "https://raw.githubusercontent.com/jamsinclair/open-anki-jlpt-decks/main/src/n1.csv"),
]


def fetch_csv_lines(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        text = resp.read().decode("utf-8", errors="replace")
    return text.splitlines()


def build_vocab():
    import csv

    existing = []
    seen = set()
    if VOCAB_OUT.exists():
        try:
            existing = json.loads(VOCAB_OUT.read_text(encoding="utf-8"))
            seen = {item.get("kanji") for item in existing if item.get("kanji")}
            print(f"Kept {len(existing)} existing vocab entries.")
        except Exception as e:
            print(f"Could not read existing vocab.json ({e}), starting fresh.")

    results = list(existing)
    added = 0

    for level, url in VOCAB_URLS:
        try:
            print(f"Downloading {level} vocab from {url} ...")
            lines = fetch_csv_lines(url)
            reader = csv.DictReader(lines)
            for row in reader:
                expr = (row.get("expression") or "").strip()
                reading = (row.get("reading") or "").strip()
                meaning = (row.get("meaning") or "").strip()
                if not expr or expr in seen:
                    continue
                seen.add(expr)
                results.append({
                    "id": f"v_jlpt_{level}_{added}",
                    "level": level,
                    "tag": "JLPT",
                    "kanji": expr,
                    "reading": reading,
                    "meaning": meaning[:120],
                    "example": "",
                    "exampleEn": "",
                })
                added += 1
        except Exception as e:
            print(f"Skipping {url} ({e})")

    VOCAB_OUT.parent.mkdir(parents=True, exist_ok=True)
    VOCAB_OUT.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Done! Added {added} vocab items. Total in {VOCAB_OUT}: {len(results)}")


def build_grammar():
    extra_grammar = [
        {"id": "g_ext_1", "level": "N3", "bjtBand": "J4–J3", "pattern": "～ために", "meaning": "In order to / for the purpose of", "structure": "V-dict / N+の + ために", "exampleJp": "売上を伸ばすために新戦略を立てる。", "exampleEn": "Formulate a new strategy in order to boost sales."},
        {"id": "g_ext_2", "level": "N3", "bjtBand": "J4–J3", "pattern": "～ことにする", "meaning": "To decide to (personal/company decision)", "structure": "V-dict / V-ない + ことにする", "exampleJp": "来週からリモートワークを週3日にすることにしました。", "exampleEn": "We decided to do remote work 3 days a week starting next week."},
        {"id": "g_ext_3", "level": "N3", "bjtBand": "J4–J3", "pattern": "～ことになる", "meaning": "It has been decided that / turns out that", "structure": "V-dict / V-ない + ことになる", "exampleJp": "来月大阪支店へ出張することになりました。", "exampleEn": "It has been decided that I will go on a business trip to Osaka next month."},
        {"id": "g_ext_4", "level": "N2", "bjtBand": "J3–J2", "pattern": "～にあたって", "meaning": "On the occasion of / prior to doing something important", "structure": "N / V-dict + にあたって", "exampleJp": "新規プロジェクトの立ち上げにあたって会議を行う。", "exampleEn": "Hold a meeting prior to launching the new project."},
        {"id": "g_ext_5", "level": "N2", "bjtBand": "J3–J2", "pattern": "～うえで", "meaning": "After doing / upon doing", "structure": "V-た / N+の + うえで", "exampleJp": "内容をご確認のうえでご返信ください。", "exampleEn": "Please reply after confirming the contents."},
        {"id": "g_ext_6", "level": "N2", "bjtBand": "J3–J2", "pattern": "～に限り（かぎり）", "meaning": "Limited to / only for", "structure": "N + に限り", "exampleJp": "本日ご契約のお客様に限り割引いたします。", "exampleEn": "Discount applies only to customers who sign today."},
        {"id": "g_ext_7", "level": "N2", "bjtBand": "J3–J2", "pattern": "～に関して（にかんして）", "meaning": "Regarding / with respect to (formal)", "structure": "N + に関して", "exampleJp": "本件に関してご不明な点があればお知らせください。", "exampleEn": "Please let us know if you have any questions regarding this matter."},
        {"id": "g_ext_8", "level": "N2", "bjtBand": "J3–J2", "pattern": "～を通じて（をつうじて）", "meaning": "Through / via (a medium or person)", "structure": "N + を通じて", "exampleJp": "代理店を通じて製品を販売しています。", "exampleEn": "We sell our products through an agency."},
        {"id": "g_ext_9", "level": "N1", "bjtBand": "J2–J1+", "pattern": "～に鑑み（にかんがみ）", "meaning": "In light of / considering (formal)", "structure": "N + に鑑み", "exampleJp": "諸般の事情に鑑み、計画を見直す。", "exampleEn": "In light of various circumstances, we will review the plan."},
        {"id": "g_ext_10", "level": "N1", "bjtBand": "J2–J1+", "pattern": "～を問わず（をとわず）", "meaning": "Regardless of / irrespective of", "structure": "N + を問わず", "exampleJp": "経験の有無を問わずご応募いただけます。", "exampleEn": "You may apply regardless of experience."},
        {"id": "g_ext_11", "level": "N1", "bjtBand": "J2–J1+", "pattern": "～かねない", "meaning": "Might / runs the risk of (negative outcome)", "structure": "V-stem + かねない", "exampleJp": "対応が遅れれば信頼を失いかねない。", "exampleEn": "If the response is delayed, we risk losing trust."},
        {"id": "g_ext_12", "level": "N1", "bjtBand": "J2–J1+", "pattern": "～を余儀なくされる", "meaning": "To be forced/compelled to", "structure": "N + を余儀なくされる", "exampleJp": "供給不足により減産を余儀なくされた。", "exampleEn": "We were forced to cut production due to supply shortages."},
    ]

    existing = []
    seen = set()
    if GRAMMAR_OUT.exists():
        try:
            existing = json.loads(GRAMMAR_OUT.read_text(encoding="utf-8"))
            seen = {g.get("id") for g in existing}
        except Exception:
            existing = []

    results = list(existing)
    added = 0
    for item in extra_grammar:
        if item["id"] not in seen:
            results.append(item)
            added += 1

    GRAMMAR_OUT.parent.mkdir(parents=True, exist_ok=True)
    GRAMMAR_OUT.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Done! Added {added} grammar items. Total in {GRAMMAR_OUT}: {len(results)}")


if __name__ == "__main__":
    build_vocab()
    build_grammar()
