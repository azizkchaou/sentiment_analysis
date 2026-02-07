# Module 2 — Analyse de Sentiment du Marché BVMT (FR / AR)

Ce module fournit une analyse de sentiment quotidienne des actualités financières tunisiennes
pour les entreprises cotées à la BVMT (Bourse de Tunis).

Il est conçu comme un module **autonome**, **explicable** et **réaliste**,
conforme aux exigences du hackathon IHEC-CODELAB 2.0.

---

## 🎯 Objectifs du module

- Collecter des actualités financières tunisiennes (FR / AR)
- Analyser le sentiment du marché pour chaque entreprise cotée
- Produire un score de sentiment journalier agrégé par ticker BVMT
- Fournir une sortie claire, intégrable dans une API ou un dashboard

---

## 📰 Sources d’actualités utilisées

- **BVMT** — Actualités des émetteurs (source officielle)
- **Ilboursa** — Actualité boursière tunisienne
- **Tustex** — Dépêches économiques tunisiennes

Ces sources couvrent des contenus en français et en arabe.

---

## 🧠 Approche NLP

- Modèle multilingue pré-entraîné (français / arabe)
- Classification du sentiment en :
  - `positive`
  - `neutral`
  - `negative`
- Aucun fine-tuning (zero-shot / pretrained uniquement)
- Agrégation quotidienne par entreprise

L’objectif est l’aide à la décision, **pas le trading automatique**.

---

## 🗂️ Structure du module

sentiment_module/
├── scrapers/ # Collecte des actualités
├── nlp/ # Détection langue, sentiment, mapping tickers
├── pipeline.py # Orchestration du module
├── config.yaml # Liste des tickers BVMT + alias
├── requirements.txt
└── output/
└── daily_sentiment.jsonl


---

## ▶️ Installation

### 1. Créer un environnement Python (recommandé)
```bash
python -m venv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate      # Windows

2. Installer les dépendances
pip install -r requirements.txt

▶️ Exécution du module

Depuis le dossier sentiment_module :

python pipeline.py

📤 Format de sortie

Le module génère un fichier :

output/daily_sentiment.jsonl