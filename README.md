BJT Part 3 & JLPT Trainer

A lightweight, GitHub Pages-ready trainer for BJT Part 3 (Reading Comprehension), Business Grammar, JLPT N4–N1 Kanji & Vocabulary, and Obenkyo-style Multi-Response Tests.

Project Structure

bjt-trainer/
├── index.html          # Main UI, Quiz & Obenkyo Test Engine
├── README.md           # Setup & Git workflow guide
└── data/
    ├── kanji.json      # Expandable JLPT N5–N1 Kanji database
    └── vocab.json      # Expandable JLPT N5–N1 Vocabulary database


Quick Start with Git & GitHub Pages

Create a new repository on GitHub (e.g. bjt-trainer).

Initialize Git locally in your project folder:

git init
git add .
git commit -m "Initial commit: split app and JSON databases"
git branch -M main
git remote add origin https://github.com/<YOUR-USERNAME>/bjt-trainer.git
git push -u origin main


Enable GitHub Pages:

Go to Settings → Pages in your GitHub repository.

Under Build and deployment, select Deploy from a branch.

Choose main and / (root), then click Save.

Your trainer will be live at https://<YOUR-USERNAME>.github.io/bjt-trainer/.

Expanding the Database

Simply append new objects to data/kanji.json or data/vocab.json using the format below—index.html will automatically load them when hosted on GitHub Pages (and fall back to its built-in 160 items if opened offline).

{
  "id": "k_custom_1",
  "level": "N2",
  "tag": "Finance",
  "kanji": "決算",
  "reading": "けっさん",
  "meaning": "Settlement of accounts / Financial results",
  "example": "今期の決算報告書を確認する。",
  "exampleEn": "Review this term's financial results report."
}
