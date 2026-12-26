name: Update Kanji Database

on:
  workflow_dispatch:

permissions:
  contents: write

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Run fetch_2000_kanji.py
        run: python3 scripts/fetch_2000_kanji.py

      - name: Commit and push updated kanji.json
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "github-actions[bot]@users.noreply.github.com"
          git add data/kanji.json
          git diff --staged --quiet || (git commit -m "Auto-expand database to 2,100+ Joyo/JLPT kanji" && git push)