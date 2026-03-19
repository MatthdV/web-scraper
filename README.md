# 🔍 Web Scraper

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Advanced web scraping with JavaScript rendering using Playwright.

## 🎯 Features

- **JavaScript Rendering** : Full browser automation
- **Authentication** : Cookie-based login
- **Data Extraction** : CSS selector support
- **Screenshots** : Visual capture
- **PDF Generation** : Export pages

## 🚀 Usage

```bash
# Basic scraping
python3 scripts/scrape.py https://example.com

# With JavaScript rendering
python3 scripts/scrape.py https://spa-app.com --render-js

# With authentication
python3 scripts/scrape.py https://private.com --cookies "session=abc123"

# Extract specific elements
python3 scripts/scrape.py https://site.com --extract "h1,h2,.content" --output json

# Screenshot
python3 scripts/scrape.py https://site.com --screenshot page.png
```

## 📊 Use Cases

- **Portfolio scraping** : Dynamic sites (React, Vue, Angular)
- **Job boards** : LinkedIn, Indeed
- **Dashboard capture** : Screenshots for reporting
- **Data extraction** : Structured content

## 🔧 Dependencies

```bash
pip install playwright
playwright install chromium
```

## 👨‍💻 Auteur

**Matthieu de Villele** - Automation & AI Engineer
- Portfolio: [matthieudevillele.com](https://matthieudevillele.com)
- LinkedIn: [linkedin.com/in/matthieu-devillele](https://linkedin.com/in/matthieu-devillele)

---

*Part of the AI Automation Toolkit.*
