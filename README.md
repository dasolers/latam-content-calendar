# 🗓️ LATAM Content Calendar Generator

**Bilingual Social Media Content Calendar** — Generates monthly content calendars optimized for Latin American and Spanish-speaking markets.

Built by [David Alejandro Soler](https://linkedin.com/in/davidalejandrosoler) | [Portfolio](https://dasolers.github.io/portfolio-website)

---

## 🚀 What it does

- Generates **monthly content calendars** with daily post ideas in Spanish and English
- Covers **5 LATAM markets**: Colombia, Mexico, España, Argentina, US Hispanic
- Provides **market-specific guides** — peak hours, top platforms, content style
- Recommends **best times and formats** per content type
- Calculates **engagement scores** for each post type
- Exports to **JSON** for integration with scheduling tools

---

## 📸 Sample Output

```
══════════════════════════════════════════════════════════
  📅 CONTENT CALENDAR — MAYO 2026
  Market: Colombia

  📆 SEMANA 20

  📚 LUNES 2026-05-11
     Platform:     Instagram
     Type:         Educational / Educativo
     Format:       Carrusel
     Best Time:    12:00 PM
     💬 ES: 5 herramientas gratuitas para gestionar redes sociales
     💬 EN: 5 free tools to manage social media
     📊 Engagement Score: 8.5/10

  🔥 MARTES 2026-05-12
     Platform:     TikTok
     Type:         Trending / Tendencia
     Format:       Reel
     Best Time:    7:00 PM
     💬 ES: El contenido en español está dominando TikTok
     💬 EN: Spanish content is dominating TikTok
     📊 Engagement Score: 9.5/10
```

---

## 🌎 Markets Supported

| Market | Flag | Timezone | Top Platforms |
|---|---|---|---|
| Colombia | 🇨🇴 | UTC-5 | Instagram, TikTok, Facebook |
| Mexico | 🇲🇽 | UTC-6 | Facebook, Instagram, TikTok |
| España | 🇪🇸 | UTC+1 | Instagram, TikTok, LinkedIn |
| Argentina | 🇦🇷 | UTC-3 | Instagram, Twitter/X, TikTok |
| US Hispanic | 🇺🇸 | UTC-5/8 | Instagram, TikTok, Facebook |

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![JSON](https://img.shields.io/badge/JSON-000000?style=flat&logo=json&logoColor=white)

---

## ⚡ Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/dasolers/latam-content-calendar.git
cd latam-content-calendar
```

### 2. Run (no dependencies needed!)
```bash
python latam_content_calendar.py
```

### 3. View your results
- Terminal output — full monthly calendar
- `content_calendar_Colombia_2026_05.json` — exportable data

---

## 🔧 Customization

```python
# In main(), change these variables:
market = "Colombia"          # Colombia, Mexico, España, Argentina, Estados Unidos (Hispanic)
platforms = ["Instagram", "TikTok", "LinkedIn"]  # Your target platforms
posts_per_week = 5           # How many posts per week (1-7)
```

---

## 📊 Content Types

| Type | ES | Engagement |
|---|---|---|
| 🔥 Trending | Tendencia | 9.5/10 |
| 🤝 Community | Comunidad | 9.1/10 |
| 📚 Educational | Educativo | 8.5/10 |
| ⭐ Testimonial | Testimonio | 8.0/10 |
| 🎬 Behind the Scenes | Detrás de cámaras | 7.2/10 |
| 📣 Promotional | Promocional | 6.8/10 |

---

## 🌍 About this project

Built from real experience managing social media strategy for multi-brand companies across Latin America. During my time at JPINGLOBAL, I managed content calendars for markets in Colombia, Mexico, Bolivia, El Salvador and Costa Rica — achieving **20% growth in international customer acquisition**.

This tool automates the calendar planning process I did manually for years.

---

## 📬 Connect

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat&logo=linkedin&logoColor=white)](https://linkedin.com/in/davidalejandrosoler)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white)](https://github.com/dasolers)
[![Portfolio](https://img.shields.io/badge/Portfolio-00b4d8?style=flat&logo=google-chrome&logoColor=white)](https://dasolers.github.io/portfolio-website)

---

*Open to remote roles in Digital Marketing, Community Management, Customer Support and Software Engineering — worldwide.*
