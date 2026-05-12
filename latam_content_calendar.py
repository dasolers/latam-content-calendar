#!/usr/bin/env python3
"""
latam_content_calendar.py
=========================
LATAM Social Media Content Calendar Generator
Generates bilingual content calendars for social media in Spanish/English.

Author: David Alejandro Soler
GitHub: github.com/dasolers
LinkedIn: linkedin.com/in/davidalejandrosoler
"""

import json
import random
from datetime import datetime, timedelta
from calendar import monthrange


# ── CONTENT LIBRARY ───────────────────────────────────────────────────────────

CONTENT_TYPES = {
    "Educational": {
        "emoji": "📚",
        "es": "Educativo",
        "formats": ["Carrusel", "Video corto", "Infografía"],
        "best_days": ["Martes", "Miércoles", "Jueves"],
        "best_times": ["8:00 AM", "12:00 PM", "6:00 PM"],
        "engagement_score": 8.5
    },
    "Behind the Scenes": {
        "emoji": "🎬",
        "es": "Detrás de cámaras",
        "formats": ["Stories", "Reel", "Video"],
        "best_days": ["Lunes", "Viernes"],
        "best_times": ["9:00 AM", "5:00 PM"],
        "engagement_score": 7.2
    },
    "Community": {
        "emoji": "🤝",
        "es": "Comunidad",
        "formats": ["Pregunta", "Encuesta", "UGC"],
        "best_days": ["Miércoles", "Jueves"],
        "best_times": ["12:00 PM", "7:00 PM"],
        "engagement_score": 9.1
    },
    "Promotional": {
        "emoji": "📣",
        "es": "Promocional",
        "formats": ["Post estático", "Carrusel", "Stories"],
        "best_days": ["Martes", "Jueves"],
        "best_times": ["10:00 AM", "3:00 PM"],
        "engagement_score": 6.8
    },
    "Trending": {
        "emoji": "🔥",
        "es": "Tendencia",
        "formats": ["Reel", "TikTok", "Meme"],
        "best_days": ["Viernes", "Sábado"],
        "best_times": ["7:00 PM", "9:00 PM"],
        "engagement_score": 9.5
    },
    "Testimonial": {
        "emoji": "⭐",
        "es": "Testimonio",
        "formats": ["Post estático", "Stories", "Video"],
        "best_days": ["Lunes", "Miércoles"],
        "best_times": ["11:00 AM", "4:00 PM"],
        "engagement_score": 8.0
    }
}

LATAM_MARKETS = {
    "Colombia": {
        "flag": "🇨🇴",
        "timezone": "UTC-5 (COT)",
        "peak_hours": ["7-9 AM", "12-2 PM", "7-9 PM"],
        "top_platforms": ["Instagram", "TikTok", "Facebook", "YouTube"],
        "content_style": "Warm, storytelling-driven, community-focused",
        "hashtag_tip": "#Colombia #Bogotá #Medellín #MarketingDigital"
    },
    "Mexico": {
        "flag": "🇲🇽",
        "timezone": "UTC-6 (CST)",
        "peak_hours": ["8-10 AM", "1-3 PM", "8-10 PM"],
        "top_platforms": ["Facebook", "Instagram", "TikTok", "YouTube"],
        "content_style": "Humor-friendly, trend-driven, local pride",
        "hashtag_tip": "#Mexico #CDMX #MarketingMexico #Negocios"
    },
    "España": {
        "flag": "🇪🇸",
        "timezone": "UTC+1 (CET)",
        "peak_hours": ["8-10 AM", "2-4 PM", "9-11 PM"],
        "top_platforms": ["Instagram", "TikTok", "LinkedIn", "Twitter/X"],
        "content_style": "Direct, professional, quality-over-quantity",
        "hashtag_tip": "#España #Madrid #Barcelona #MarketingDigital"
    },
    "Argentina": {
        "flag": "🇦🇷",
        "timezone": "UTC-3 (ART)",
        "peak_hours": ["9-11 AM", "1-3 PM", "9-11 PM"],
        "top_platforms": ["Instagram", "Twitter/X", "TikTok", "YouTube"],
        "content_style": "Conversational, opinionated, culturally rich",
        "hashtag_tip": "#Argentina #BuenosAires #Marketing #Emprendimiento"
    },
    "Estados Unidos (Hispanic)": {
        "flag": "🇺🇸",
        "timezone": "UTC-5 to UTC-8",
        "peak_hours": ["7-9 AM", "12-1 PM", "7-9 PM"],
        "top_platforms": ["Instagram", "TikTok", "Facebook", "YouTube"],
        "content_style": "Bilingual ES/EN, identity-driven, aspirational",
        "hashtag_tip": "#HispanicBusiness #LatinoCommunity #Bilingüe"
    }
}

CONTENT_IDEAS = {
    "Educational": [
        {"es": "5 herramientas gratuitas para gestionar redes sociales", "en": "5 free tools to manage social media"},
        {"es": "Cómo crear contenido bilingüe que conecte con tu audiencia", "en": "How to create bilingual content that connects"},
        {"es": "Guía rápida: algoritmo de Instagram 2026", "en": "Quick guide: Instagram algorithm 2026"},
        {"es": "Por qué el contenido en español tiene mayor engagement", "en": "Why Spanish content has higher engagement"},
        {"es": "3 métricas que debes revisar cada semana", "en": "3 metrics you should check every week"},
    ],
    "Community": [
        {"es": "¿Cuál es tu mayor reto con las redes sociales? 👇", "en": "What's your biggest social media challenge? 👇"},
        {"es": "Comparte tu historia: ¿cómo empezaste tu negocio?", "en": "Share your story: how did you start your business?"},
        {"es": "Encuesta: ¿qué tipo de contenido prefieres ver?", "en": "Poll: what type of content do you prefer?"},
        {"es": "Tag a alguien que necesita leer esto 👇", "en": "Tag someone who needs to read this 👇"},
    ],
    "Trending": [
        {"es": "Este trend de TikTok está explotando en LATAM 🔥", "en": "This TikTok trend is exploding in LATAM 🔥"},
        {"es": "La IA está cambiando el marketing — te explico cómo", "en": "AI is changing marketing — here's how"},
        {"es": "El contenido en español está dominando TikTok", "en": "Spanish content is dominating TikTok"},
    ],
    "Promotional": [
        {"es": "Conoce nuestros servicios — link en bio 🔗", "en": "Check out our services — link in bio 🔗"},
        {"es": "¿Listo para llevar tu negocio al siguiente nivel?", "en": "Ready to take your business to the next level?"},
        {"es": "Trabajamos con marcas en toda Latinoamérica y EE.UU.", "en": "We work with brands across LATAM and the USA"},
    ],
    "Behind the Scenes": [
        {"es": "Un día en la vida de un community manager 📱", "en": "A day in the life of a community manager 📱"},
        {"es": "Así preparamos nuestra estrategia de contenido", "en": "How we prepare our content strategy"},
        {"es": "Lo que nadie te dice sobre trabajar en remoto", "en": "What nobody tells you about working remotely"},
    ],
    "Testimonial": [
        {"es": "Lo que dicen nuestros clientes habla por sí solo ⭐", "en": "What our clients say speaks for itself ⭐"},
        {"es": "Resultados reales de marcas reales 📈", "en": "Real results from real brands 📈"},
    ]
}

DAYS_ES = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
MONTHS_ES = ["", "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
             "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]


# ── CALENDAR GENERATOR ────────────────────────────────────────────────────────

def get_day_name_es(date):
    return DAYS_ES[date.weekday()]


def generate_post_for_day(date, platform, market, post_index):
    """Generate a single post entry for a given day"""
    day_name = get_day_name_es(date)

    # Select content type based on day
    if day_name in ["Sábado", "Domingo"]:
        content_type = random.choice(["Trending", "Community", "Behind the Scenes"])
    elif day_name in ["Lunes"]:
        content_type = random.choice(["Educational", "Behind the Scenes", "Testimonial"])
    elif day_name in ["Viernes"]:
        content_type = random.choice(["Trending", "Community", "Promotional"])
    else:
        content_type = random.choice(list(CONTENT_TYPES.keys()))

    ct_data = CONTENT_TYPES[content_type]
    ideas = CONTENT_IDEAS.get(content_type, [{"es": "Contenido del día", "en": "Daily content"}])
    idea = random.choice(ideas)
    best_time = random.choice(ct_data["best_times"])
    format_type = random.choice(ct_data["formats"])

    return {
        "date": date.strftime("%Y-%m-%d"),
        "day_es": day_name,
        "platform": platform,
        "market": market,
        "content_type": content_type,
        "content_type_es": ct_data["es"],
        "emoji": ct_data["emoji"],
        "idea_es": idea["es"],
        "idea_en": idea["en"],
        "format": format_type,
        "best_time": best_time,
        "engagement_score": ct_data["engagement_score"]
    }


def generate_monthly_calendar(year, month, platforms, market, posts_per_week=5):
    """Generate a full monthly content calendar"""
    calendar = []
    _, days_in_month = monthrange(year, month)

    post_count = 0
    for day in range(1, days_in_month + 1):
        date = datetime(year, month, day)
        day_name = get_day_name_es(date)

        # Skip Sundays unless it's a special platform
        if day_name == "Domingo" and posts_per_week < 7:
            continue

        # Rotate platforms
        platform = platforms[post_count % len(platforms)]
        post = generate_post_for_day(date, platform, market, post_count)
        calendar.append(post)
        post_count += 1

    return calendar


# ── REPORT GENERATOR ──────────────────────────────────────────────────────────

def print_market_guide(market_name):
    """Print market-specific guide"""
    if market_name not in LATAM_MARKETS:
        print(f"Market '{market_name}' not found. Available: {list(LATAM_MARKETS.keys())}")
        return

    m = LATAM_MARKETS[market_name]
    sep = "─" * 60
    print(f"\n{sep}")
    print(f"  {m['flag']} MARKET GUIDE: {market_name.upper()}")
    print(sep)
    print(f"  🕐 Timezone:      {m['timezone']}")
    print(f"  ⏰ Peak Hours:    {', '.join(m['peak_hours'])}")
    print(f"  📱 Top Platforms: {', '.join(m['top_platforms'])}")
    print(f"  🎨 Content Style: {m['content_style']}")
    print(f"  #️⃣  Hashtag Tips:  {m['hashtag_tip']}")
    print(sep)


def print_calendar_report(calendar, year, month, market):
    """Print formatted calendar report"""
    sep = "═" * 70
    thin = "─" * 70

    print(f"\n{sep}")
    print(f"  📅 CONTENT CALENDAR — {MONTHS_ES[month].upper()} {year}")
    print(f"  Calendario de Contenido — {MONTHS_ES[month]} {year}")
    print(f"  Market / Mercado: {market}")
    print(f"  Generated by: David Alejandro Soler | github.com/dasolers")
    print(sep)

    current_week = None
    for post in calendar:
        date = datetime.strptime(post["date"], "%Y-%m-%d")
        week_num = date.isocalendar()[1]

        if week_num != current_week:
            current_week = week_num
            print(f"\n  📆 SEMANA {week_num}")
            print(f"  {thin}")

        print(f"\n  {post['emoji']} {post['day_es'].upper()} {post['date']}")
        print(f"     Platform:     {post['platform']}")
        print(f"     Type/Tipo:    {post['content_type']} / {post['content_type_es']}")
        print(f"     Format:       {post['format']}")
        print(f"     Best Time:    {post['best_time']}")
        print(f"     💬 ES: {post['idea_es']}")
        print(f"     💬 EN: {post['idea_en']}")
        print(f"     📊 Engagement Score: {post['engagement_score']}/10")

    # Summary stats
    print(f"\n{sep}")
    print(f"  📊 MONTHLY SUMMARY / RESUMEN MENSUAL")
    print(sep)
    print(f"  Total posts planned:    {len(calendar)}")

    platforms_count = {}
    types_count = {}
    for post in calendar:
        platforms_count[post["platform"]] = platforms_count.get(post["platform"], 0) + 1
        types_count[post["content_type"]] = types_count.get(post["content_type"], 0) + 1

    print(f"\n  Posts by platform:")
    for plat, count in sorted(platforms_count.items(), key=lambda x: x[1], reverse=True):
        bar = "█" * count
        print(f"    {plat:<20} {bar} ({count})")

    print(f"\n  Posts by type:")
    for ctype, count in sorted(types_count.items(), key=lambda x: x[1], reverse=True):
        emoji = CONTENT_TYPES[ctype]["emoji"]
        print(f"    {emoji} {ctype:<22} ({count})")

    avg_engagement = sum(p["engagement_score"] for p in calendar) / len(calendar)
    print(f"\n  Average engagement score: {avg_engagement:.1f}/10")
    print(sep)


def export_calendar_json(calendar, year, month, market):
    """Export calendar to JSON"""
    filename = f"content_calendar_{market.replace(' ', '_')}_{year}_{month:02d}.json"
    data = {
        "generated_at": datetime.now().isoformat(),
        "author": "David Alejandro Soler",
        "github": "github.com/dasolers",
        "market": market,
        "period": f"{MONTHS_ES[month]} {year}",
        "total_posts": len(calendar),
        "posts": calendar
    }
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"\n✅ Calendar exported to: {filename}")
    return filename


# ── MAIN ──────────────────────────────────────────────────────────────────────

def main():
    print("\n🗓️  LATAM Content Calendar Generator")
    print("   by David Alejandro Soler | github.com/dasolers\n")

    # Configuration
    now = datetime.now()
    year = now.year
    month = now.month
    market = "Colombia"
    platforms = ["Instagram", "TikTok", "LinkedIn"]
    posts_per_week = 5

    # Show market guide
    print_market_guide(market)

    # Generate calendar
    print(f"\n⚙️  Generating calendar for {MONTHS_ES[month]} {year}...")
    calendar = generate_monthly_calendar(year, month, platforms, market, posts_per_week)

    # Print report
    print_calendar_report(calendar, year, month, market)

    # Export JSON
    export_calendar_json(calendar, year, month, market)

    # Show all available markets
    print(f"\n🌎 Available markets / Mercados disponibles:")
    for mkt, data in LATAM_MARKETS.items():
        print(f"   {data['flag']} {mkt}")

    print(f"\n💡 To change market, edit 'market' variable in main()")
    print(f"   Available: {list(LATAM_MARKETS.keys())}\n")
    print("✅ Calendar generation complete! / ¡Calendario generado!\n")


if __name__ == "__main__":
    main()
