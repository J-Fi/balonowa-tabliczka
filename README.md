# Balonowa tabliczka

Gra edukacyjna do nauki tabliczki mnożenia 1–10 dla dzieci z ADHD i autyzmem atypowym.
Wymagania i reguły gry: [docs/SPECYFIKACJA.md](docs/SPECYFIKACJA.md).

## Architektura

- `static/index.html` – cała gra (HTML + CSS + JS, bez frameworków). Dane zapisywane w `localStorage` przeglądarki (klucz `bt_v1`).
- `app/main.py` – serwer FastAPI: serwuje grę pod `/`, `/health` do monitoringu, kompresja gzip, nagłówki bezpieczeństwa.
- `Procfile`, `.python-version`, `requirements.txt` – konfiguracja Heroku (buildpack Python).

## Uruchomienie lokalne

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
pytest --cov=app
```

## Wdrożenie na Heroku

```bash
heroku login
heroku create balonowa-tabliczka --region eu
git push heroku main
heroku open
```

Alternatywa: GitHub → Heroku Dashboard → Deploy → Deployment method: GitHub → Enable Automatic Deploys (gałąź `main`).

## Ograniczenia

- Postępy dziecka są zapisywane na danym urządzeniu i w danej przeglądarce. Inne urządzenie = osobne, puste dane.
- Dane z wersji na claude.ai nie przenoszą się automatycznie.
