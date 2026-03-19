---
name: web-scraper
description: Advanced web scraping skill using Playwright for JavaScript-rendered sites. Can extract content from dynamic websites, portfolios, job boards, and any modern web application. Supports screenshot capture, PDF generation, and structured data extraction.
---

# 🔍 Web Scraper — Extraction Avancée

Scraping de sites modernes avec rendu JavaScript.

## Capacités

- **Rendu JavaScript** : Playwright pour sites dynamiques
- **Screenshots** : Capture visuelle des pages
- **PDF Generation** : Export pages en PDF
- **Data Extraction** : Extraction structurée (JSON, CSV)
- **Authentication** : Support cookies et sessions

## Utilisation

```bash
# Scraper un site simple
python3 scripts/scrape.py https://example.com

# Avec rendu JavaScript
python3 scripts/scrape.py https://spa-react-app.com --render-js

# Avec authentification
python3 scripts/scrape.py https://private-site.com --cookies "session=abc123"

# Extraction structurée
python3 scripts/scrape.py https://site.com --extract "h1,h2,.content" --output json
```

## Exemples

### Portfolio dynamique
```bash
python3 scripts/scrape.py https://matthieudevillele.com/fr \
  --render-js \
  --wait-for "main" \
  --extract "h1,h2,p,.project" \
  --output portfolio.json
```

### LinkedIn profil
```bash
python3 scripts/scrape.py https://linkedin.com/in/matthieu-devillele \
  --render-js \
  --cookies "li_at=...;JSESSIONID=..." \
  --output linkedin-profile.json
```

## Dépendances

```bash
pip install playwright
playwright install chromium
```
