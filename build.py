#!/usr/bin/env python3
"""Génère index.html, contact.vcf et qr.png à partir de CONFIG.

Changer de nom = modifier CONFIG["name"] (et éventuellement "domain"/"email"),
puis relancer :  python3 build.py
"""
import pathlib, html

CONFIG = {
    "name": "Hailp",                       # ← le nom de la boîte, en 1 ligne
    "tagline": "Conseil et agents IA sur-mesure",
    "url": "https://hailp.tech",
    "qr_url": "https://alexwattel1.github.io",  # QR volontairement sur l’URL neutre : redirige vers hailp.tech, survit à un changement de domaine
    "person": "Alexandre Wattel",
    "role": "Fondateur · Conseil et agents IA",
    "phone": "+33 6 58 43 88 24",
    "phone_raw": "+33658438824",
    "email": "alexandre@hailp.tech",
    "linkedin": "https://www.linkedin.com/in/alexandre-wattel-652303a8/",
    "city": "Lyon",
    "aimpct": "/ai-mpct.html",          # page produit sur le site (ex-lien vers ai-mpct.com, le site de Mathieu)
    "calendly": "https://calendly.com/alexandre-hailp/30min",
}

ROOT = pathlib.Path(__file__).parent


def vcard(c):
    first, last = c["person"].split(" ", 1)
    return "\r\n".join([
        "BEGIN:VCARD", "VERSION:3.0",
        f"N:{last};{first};;;", f"FN:{c['person']}",
        f"ORG:{c['name']}", f"TITLE:{c['role'].replace('·', '-')}",
        f"TEL;TYPE=CELL:{c['phone_raw']}", f"EMAIL;TYPE=WORK:{c['email']}",
        f"URL:{c['url']}", f"X-SOCIALPROFILE;TYPE=linkedin:{c['linkedin']}",
        f"ADR;TYPE=WORK:;;;{c['city']};;;France",
        f"NOTE:{c['tagline']}. Rencontré via le QR code.",
        "END:VCARD", "",
    ])


import json

TOOLS = {
    "mails": ("Mails", '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>'),
    "agenda": ("Agenda", '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>'),
    "crm": ("CRM", '<circle cx="9" cy="8" r="3"/><path d="M3 20v-1a6 6 0 0 1 12 0v1"/><path d="M16 4.5a3 3 0 0 1 0 6M21 20v-1a5 5 0 0 0-3-4.6"/>'),
    "reunions": ("Réunions", '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>'),
    "fichiers": ("Fichiers", '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>'),
    "logiciel": ("Logiciel métier", '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M9 9v11"/>'),
    "web": ("Web", '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>'),
    "memoire": ("Mémoire", '<circle cx="6" cy="7" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M8.3 8.2 10.8 16M15.9 7.6l-2.7 8.3M8.5 7h7"/>'),
}
CATS = {"commercial": "Commercial", "admin": "Administratif", "pilotage": "Pilotage", "equipe": "Équipe"}
NAV = [("/", "Second"), ("/cas-usage.html", "Cas d'usage"), ("/memoire.html", "La mémoire")]


def sprite():
    s = "".join(f'<symbol id="t-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" '
                f'stroke-linecap="round" stroke-linejoin="round">{d}</symbol>' for k, (_, d) in TOOLS.items())
    return s


def tools_js():
    return "window.HAILP_TOOLS=" + json.dumps({k: v[0] for k, v in TOOLS.items()}, ensure_ascii=False) + ";"


def nav(active):
    links = "".join(f'<a href="{h}"{" class=on aria-current=page" if h == active else ""}>{t}</a>' for h, t in NAV)
    return f'''<div class="nav-shell">
  <div class="nav">
    <a class="brand" href="/" aria-label="{{name}}, accueil"><svg class="brand-icon"><use href="#logo"/></svg><span>H<span class="ai">ai</span>lp</span></a>
    <nav class="menu" id="menu" aria-label="Navigation">{links}<a href="/#rdv">Rendez-vous</a></nav>
    <a class="btn btn-primary btn-sm" href="/#rdv">Échanger 30 min <span class="arr"><svg width="14" height="14"><use href="#i-arrow"/></svg></span></a>
    <button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="menu"><svg class="l" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg><svg class="x" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
  </div>
</div>'''


def chip(k):
    return f'<span class="tool"><svg><use href="#t-{k}"/></svg>{TOOLS[k][0]}</span>'


def mode(m):
    return f'<span class="mode {m}">{"Vous le demandez" if m == "ask" else "Automatique"}</span>'


BRAND = {"mails": "b-outlook", "agenda": "b-gcal", "crm": "b-hubspot", "reunions": "b-teams", "fichiers": "b-onedrive",
         "logiciel": "b-erp", "web": "b-chrome", "memoire": "b-memoire"}


def illu(c, full=False):
    """Illustration de carte : la demande (ou la tâche programmée), le résultat et les outils qui flottent autour."""
    e = html.escape
    first = c["steps"][0]
    if first["t"] == "you":
        ask = f'<span class="i-ask">{"<svg class=mic><use href=#t-reunions /></svg>" if first.get("voice") else ""}« {e(first["text"][:52] + ("…" if len(first["text"]) > 52 else ""))} »</span>'
    else:
        ask = f'<span class="i-ask auto"><svg><use href="#t-agenda"/></svg>{e(c["ctx"])}</span>'
    items = next(x for x in c["steps"] if x["t"] == "res")["items"]
    if full:  # page d'accueil : toutes les actions faites d'une seule demande
        out = "".join(f'<span class="i-li"><svg><use href="#i-check"/></svg>{e(i)}</span>' for i in items)
        res = f'<b>{len(items)} actions prêtes à relire</b>{out}'
    else:
        res = f'<b>Prêt à relire</b>{e(items[0])}'
    logos = '<span class="i-logos">' + "".join(f'<svg><use href="#{BRAND[k]}"/></svg>' for k in c["tools"][:4]) + "</span>"
    return (f'<div class="illu illu-{c["cat"]}" aria-hidden="true">{logos}{ask}'
            f'<span class="i-res"><span class="i-av"><svg><use href="#logo"/></svg></span><span>{res}</span></span></div>')


def cards(cases, full=False):
    e = html.escape
    return "\n".join(
        f'''<button class="case rv" type="button" data-case="{c["id"]}" data-cat="{c["cat"]}">{illu(c, full)}<span class="case-body"><h3>{e(c["title"])}</h3><p>{e(c["short"])}</p><span class="play"><svg><use href="#i-play"/></svg>Voir en situation</span></span></button>'''
        for c in cases)


def articles(cases):
    e = html.escape
    out = []
    for c in cases:
        out.append(f'''<article class="uc rv" id="{c["id"]}" data-cat="{c["cat"]}">
  <div class="uc-head"><span class="cat">{CATS[c["cat"]]}</span></div>
  <h2>{e(c["title"])}</h2>
  <p class="uc-short">{e(c["short"])}</p>
  <div class="uc-grid">
    <div><h3>Le problème</h3><p>{e(c["pb"])}</p></div>
    <div><h3>Ce que fait Second</h3><p>{e(c["how"])}</p></div>
    <div><h3>Ce que vous validez</h3><p>{e(c["valid"])}</p></div>
  </div>
  <div class="uc-foot"><div class="tools">{"".join(chip(k) for k in c["tools"])}</div><button class="btn btn-ghost" type="button" data-case="{c["id"]}">Voir la simulation <span class="arr"><svg width="14" height="14"><use href="#i-play"/></svg></span></button></div>
</article>''')
    return "\n".join(out)


def page(c, tpl, active):
    # Remplacement ciblé des {clé} : le CSS et le JS du template gardent leurs accolades simples.
    cases = json.loads((ROOT / "cas.json").read_text(encoding="utf-8"))
    out = (ROOT / tpl).read_text(encoding="utf-8")
    blocks = {
        "nav": nav(active), "sprite_tools": sprite(), "tools_js": tools_js(),
        "cards_home": cards([x for x in cases if x.get("home")], full=True),
        "cas_articles": articles(cases), "cards_all": cards(cases), "cas_count": str(len(cases)),
        "cas_json": json.dumps(cases, ensure_ascii=False).replace("</", "<\\/"),
        "partials_footer": (ROOT / "partials" / "footer.html").read_text(encoding="utf-8"),
        "partials_head": (ROOT / "partials" / "head.html").read_text(encoding="utf-8"),
        "partials_sprite": (ROOT / "partials" / "sprite.html").read_text(encoding="utf-8"),
        "partials_brands": (ROOT / "partials" / "brands.html").read_text(encoding="utf-8"),
        "partials_fiche": (ROOT / "partials" / "fiche.html").read_text(encoding="utf-8"),
        "partials_calendly": (ROOT / "partials" / "calendly.html").read_text(encoding="utf-8"),
    }
    for k in ["partials_head", "partials_sprite", "partials_brands", "partials_calendly", "partials_fiche", "partials_footer", "nav"]:
        out = out.replace("{" + k + "}", blocks[k])
    for k, v in blocks.items():
        out = out.replace("{" + k + "}", v)
    for k, v in c.items():
        out = out.replace("{" + k + "}", html.escape(v))
    return out


PAGES = [("template.html", "index.html", "/"),
         ("template-cas.html", "cas-usage.html", "/cas-usage.html"),
         ("template-memoire.html", "memoire.html", "/memoire.html"),
         ("template-recrutement.html", "cabinet-recrutement/index.html", ""),
         ("template-habitat.html", "artisans-habitat/index.html", "")]  # exemple complet, lié depuis Cas d'usage (noindex)


def qr(c):
    import qrcode
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=20, border=2)
    q.add_data(c["qr_url"])
    q.make(fit=True)
    q.make_image(fill_color="#0B1B24", back_color="white").save(ROOT / "qr.png")


if __name__ == "__main__":
    (ROOT / "artisans-habitat").mkdir(exist_ok=True)
    for tpl, out, active in PAGES:
        (ROOT / out).write_text(page(CONFIG, tpl, active), encoding="utf-8")
    (ROOT / "contact.vcf").write_text(vcard(CONFIG), encoding="utf-8")
    qr(CONFIG)
    print("OK →", CONFIG["name"], "|", CONFIG["url"])
