"""Builds theuniera.com into ../docs (GitHub Pages serves that folder), in six languages.

English at /, others at /ru/ /ko/ /vi/ /tr/ /az/. Text: content.py (English) + i18n/<lang>.json.
Facts come from the owner, the old site (archived 2026-12-30) and UniEra's public Instagram posts. Students appear by
first name and school only, as UniEra already posted them; university names are plain text (no logos/crests).
Run:  python src/build.py
"""
import html
import json
import pathlib
import shutil

import map as worldmap
from content import EN, LANGS, RTL

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = ROOT / "docs"
CFG = json.loads((SRC / "config.json").read_text(encoding="utf-8"))

ADDRESS = "8 E Randolph Street, Chicago, IL 60601, USA"
EMAIL = "corporate@theuniera.com"
PHONE = "+1 (312) 967-6984"
PHONE_TEL = "+13129676984"
IG = "https://www.instagram.com/uniera.llc/"

RESULTS = [
    ("2026", "Javid", "Cornell University", "", "https://www.instagram.com/p/DheqlSihVCP/"),
    ("2026", "Salman", "Harvard University", "", "https://www.instagram.com/p/DhcUEmKRakj/"),
    ("2026", "Ramiz", "Columbia University", "", "https://www.instagram.com/p/DWft2qGjr3-/"),
    ("2026", "Eljan", "UC Berkeley", "Political Science", "https://www.instagram.com/p/DWZXpzRDgsF/"),
    ("2026", "Fariz", "University of Chicago", "", "https://www.instagram.com/p/DXv10eeiKwI/"),
    ("2026", "Raul", "University of Hong Kong", "", "https://www.instagram.com/p/DY45D6PDkAL/"),
    ("2026", "Ramiz", "University of Miami", "$100,000 President's Scholarship", "https://www.instagram.com/p/DV_iZ_iiCoT/"),
    ("2026", "Tural", "Top universities in China and Europe", "100% scholarship", "https://www.instagram.com/p/DZ0Puy-Dr4o/"),
    ("2026", "Aydan", "University of Edinburgh and more", "", "https://www.instagram.com/p/DY2gsSWjq7V/"),
    ("2025", "Sadig", "Stanford University", "", "https://www.instagram.com/p/DFI6tihSpdS/"),
    ("2025", "Giorgi", "Multiple universities", "$740,000 in scholarships", "https://www.instagram.com/p/DIev1bWuUOW/"),
    ("2025", "Ayan", "Vanderbilt University", "Full scholarship", "https://www.instagram.com/p/DKcs7jsuV4c/"),
    ("2025", "Elmar", "Multiple universities", "$104,000+ in scholarships", "https://www.instagram.com/p/DKcsWF9uJFj/"),
    ("2025", "Omar", "University of Rochester and NC State", "Two full scholarships", "https://www.instagram.com/p/DJU2GHzumB0/"),
    ("2025", "Adnan", "New York University", "", "https://www.instagram.com/p/DGXVwN8uaOO/"),
    ("2025", "Asmar", "UC Berkeley", "", "https://www.instagram.com/p/DF0ZmVDOVYJ/"),
    ("2025", "Sara", "Cornell University", "Sophomore admission", "https://www.instagram.com/p/DL42DgZOl6I/"),
    ("2025", "Samir", "University of Washington", "", "https://www.instagram.com/p/DJCOf0uuTR6/"),
]
# Logos from the open Simple Icons set where the company is in it; text wordmarks for the rest.
LOGOS = [("meta", "Meta"), (None, "Deloitte"), (None, "EY"), ("google", "Google"), (None, "BCG"),
         ("bankofamerica", "Bank of America"), (None, "KPMG"), ("salesforce", "Salesforce"), ("accenture", "Accenture")]


def esc(s):
    return html.escape(s, quote=True)


def load(lang):
    if lang == "en":
        return dict(EN)
    p = SRC / "i18n" / f"{lang}.json"
    tr = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    return {k: tr.get(k, v) for k, v in EN.items()}


class Page:
    def __init__(self, lang):
        self.lang, self.t = lang, load(lang)
        self.base = "" if lang == "en" else "../"           # path back to the site root
        self.home = "" if lang == "en" else f"{lang}/"

    def T(self, k):
        return esc(self.t[k]).replace("{EMAIL}", f'<a href="mailto:{EMAIL}">{EMAIL}</a>').replace("{PHONE}", f'<a href="tel:{PHONE_TEL}">{PHONE}</a>')

    def a(self, f):                                         # asset path
        return f"{self.base}assets/{f}"

    def render(self, name, title, desc, body):
        nav = "".join(f'<a href="{h}"{" class=on" if h == name else ""}>{self.T(k)}</a>' for h, k in
                      [("index.html", "nav_home"), ("results.html", "nav_results"), ("services.html", "nav_services"),
                       ("about.html", "nav_about"), ("contact.html", "nav_contact")])
        langs = "".join(f'<a href="{self.base}{"" if c == "en" else c + "/"}{name}" hreflang="{c}"{" class=on" if c == self.lang else ""}>{n}</a>'
                        for c, n in LANGS)
        alts = "".join(f'<link rel="alternate" hreflang="{c}" href="https://theuniera.com/{"" if c == "en" else c + "/"}{name}">' for c, _ in LANGS)
        cur = dict(LANGS)[self.lang]
        return f"""<!DOCTYPE html>
<html lang="{self.lang}"{' dir="rtl"' if self.lang in RTL else ''}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="https://theuniera.com/assets/og.png">{alts}
<link rel="icon" href="{self.a('favicon.png')}"><link rel="stylesheet" href="{self.base}site.css">
</head><body>
<div class="progress" aria-hidden="true"></div>
<header class="site-head"><div class="wrap">
<a class="logo" href="index.html" aria-label="UniEra Consulting"><img src="{self.a('UniEra-signature-red-black.svg')}" alt="UniEra Consulting"></a>
<button class="menu-btn" aria-label="Menu" onclick="document.querySelector('.nav').classList.toggle('open')">&#9776;</button>
<nav class="nav">{nav}
<div class="langs"><button type="button" class="lang-btn" aria-label="{self.T('lang_label')}">&#127760; {esc(cur)}</button><div class="lang-menu">{langs}</div></div>
<a class="btn" href="contact.html">{self.T('nav_cta')}</a></nav>
</div></header>
<main>{body}</main>
<footer class="site-foot"><div class="wrap"><div class="cols">
<div><img src="{self.a('UniEra-signature-white-red-for-dark-backgrounds.svg')}" alt="UniEra Consulting" style="width:180px;margin-bottom:18px">
<p>{self.T('foot_blurb')}</p><p class="small" style="color:#a89da2">{self.T('foot_remote')}</p></div>
<div><strong>{self.T('foot_contact')}</strong><p><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="tel:{PHONE_TEL}">{PHONE}</a><br>
<a href="{IG}">Instagram @uniera.llc</a></p></div>
<div><strong>{self.T('foot_office')}</strong><p>UniEra LLC<br>{ADDRESS}</p></div>
</div><div class="fine">&copy; 2026 UniEra LLC &middot; <a href="{self.base}privacy.html">{self.T('foot_privacy')}</a> &middot; {self.T('foot_fine')}</div></div></footer>
<script src="{self.base}site.js" defer></script>
</body></html>"""

    # ── pieces ──
    def tickets(self, rows, cls=""):
        return "".join(f"""<div class="ticket reveal {cls}"><span class="tag">{self.T('accepted')} &middot; {y}</span>
<div class="who">{esc(n)}</div><div class="where">{esc(u)}</div>{f'<div class="note">{esc(note)}</div>' if note else ''}
<p class="tlink"><a href="{l}" target="_blank" rel="noopener">{self.T('see_post')} &rarr;</a></p></div>""" for y, n, u, note, l in rows)

    def logos(self):
        items = "".join((f'<span class="logo-item" title="{n}"><img src="{self.a("logos/" + f + ".svg")}" alt="{n}"><b>{n}</b></span>' if f
                         else f'<span class="logo-item word" title="{n}"><b>{n}</b></span>') for f, n in LOGOS)
        return f'<div class="marquee"><div class="track">{items}{items}</div></div>'

    def num(self, i):
        t = self.t
        return (f'<div class="stat reveal"><span class="num"><span>{esc(t[f"num{i}_pre"])}</span><span class="count" data-to="{esc(t[f"num{i}"])}">0</span>'
                f'<span>{esc(t[f"num{i}_suf"])}</span></span><p>{self.T(f"num{i}_label")}</p></div>')

    # ── pages ──
    def home_page(self):
        rot = "".join(f"<span>{esc(w)}</span>" for w in self.t["hero_rotate"].split("|"))
        feed = "".join(f'<li><span class="dot"></span><b>{esc(n)}</b> &rarr; {esc(u)}{f" <em>{esc(note)}</em>" if note else ""}</li>'
                       for _, n, u, note, _ in RESULTS[:12])
        steps = "".join(f'<li data-i="{i}"><span class="bar"><i></i></span><b>{self.T(f"s{i}_t")}</b><p>{self.T(f"s{i}_d")}</p></li>' for i in range(1, 7))
        us = "".join(f"<li>{self.T(f'us_{i}')}</li>" for i in range(1, 7))
        return self.render("index.html", "UniEra Consulting | College admissions consulting, US and worldwide", self.t["hero_lead"], f"""
<section class="hero"><div class="blob b1"></div><div class="blob b2"></div><div class="wrap hero-grid">
<div class="reveal in"><span class="kicker">{self.T('hero_kicker')}</span>
<h1>{self.T('hero_h1_a')} <span class="rotator">{rot}</span><br>{self.T('hero_h1_b')}</h1>
<p class="lead">{self.T('hero_lead')}</p>
<div class="cta"><a class="btn" href="contact.html">{self.T('hero_cta1')}</a><a class="btn ghost" href="results.html">{self.T('hero_cta2')}</a></div>
<p class="langline">&#127760; {self.T('lang_note')}</p></div>
<div class="hero-side">
<div class="gigi float"><img src="{self.a('UniEra-sparrow-graduation.svg')}" alt="Gigi, the UniEra sparrow"></div>
<div class="live"><div class="live-head"><span>{self.T('live_title')}</span><span class="badge"><i></i>{self.T('live_badge')}</span></div>
<ul class="feed">{feed}</ul></div></div>
</div></section>

<section class="logos-band"><div class="wrap"><p class="kicker" style="text-align:center">{self.T('logos_title')}</p></div>{self.logos()}
<div class="wrap"><p class="small center">{self.T('logos_note')}</p></div></section>

<section class="bg-red stats"><div class="wrap grid g4">{''.join(self.num(i) for i in range(1, 5))}</div></section>

<section><div class="wrap"><span class="kicker">{self.T('acc_kicker')}</span>
<div class="row-between"><h2 class="reveal" style="max-width:760px">{self.T('acc_h2')}</h2><a class="btn ghost" href="results.html">{self.T('acc_all')}</a></div>
<hr class="headline-rule"><div class="grid g3">{self.tickets(RESULTS[:6])}</div></div></section>

<section class="bg-black mapsec"><div class="wrap"><span class="kicker">{self.T('map_kicker')}</span>
<div class="grid g2" style="align-items:end"><h2 class="reveal">{self.T('map_h2')}</h2><p class="reveal">{self.T('map_lead')}</p></div>
<div class="mapwrap reveal">{worldmap.svg()}<div class="maptip"></div></div>
<p class="small" style="color:#a89da2">{self.T('map_hint')}</p></div></section>

<section class="bg-pale"><div class="wrap grid g2" style="align-items:center">
<div class="reveal"><span class="kicker">{self.T('us_kicker')}</span><h2>{self.T('us_h2')}</h2><p class="lead">{self.T('us_lead')}</p>
<a class="btn" href="contact.html">{self.T('hero_cta1')}</a></div>
<ul class="ticks reveal">{us}</ul></div></section>

<section><div class="wrap"><span class="kicker">{self.T('how_kicker')}</span><h2 class="reveal">{self.T('how_h2')}</h2>
<div class="stepper reveal" data-step="{self.T('step')}" data-of="{self.T('of')}"><div class="stepper-count"></div><ol>{steps}</ol></div></div></section>

<section class="bg-paper"><div class="wrap"><span class="kicker">{self.T('svc_kicker')}</span><h2>{self.T('svc_h2')}</h2>
<p class="lead">{self.T('svc_lead')}</p><div class="grid g4" style="margin-top:28px">
{''.join(f'<a class="card tilt reveal" href="services.html#s{i}"><span class="card-num">0{i}</span><h3>{self.T(f"svc{i}_t")}</h3><p>{self.T(f"svc{i}_d")}</p><span class="more">{self.T("learn_more")} &rarr;</span></a>' for i in range(1, 9))}
</div></div></section>

<section class="bg-red final"><div class="wrap center">
<img class="float" src="{self.a('UniEra-sparrow-delivering-letter.svg')}" alt="" style="width:170px;margin:0 auto 18px;background:#F2C4C4;border-radius:50%;padding:16px">
<h2>{self.T('cta_h2')}</h2><p class="lead" style="margin:0 auto 24px">{self.T('cta_lead')}</p>
<a class="btn light" href="contact.html">{self.T('cta_btn')}</a></div></section>""")

    def results_page(self):
        years = {}
        for r in RESULTS:
            years.setdefault(r[0], []).append(r)
        blocks = "".join(f'<h2 class="reveal" style="margin-top:56px">{self.T("res_class")} {y}</h2><hr class="headline-rule"><div class="grid g3">{self.tickets(rows)}</div>'
                         for y, rows in years.items())
        return self.render("results.html", f"{self.t['res_title']} | UniEra Consulting", self.t["res_lead"], f"""
<section class="hero small-hero"><div class="blob b1"></div><div class="wrap hero-grid"><div class="reveal in">
<span class="kicker">{self.T('res_title')}</span><h1>{self.T('res_h1')}</h1><p class="lead">{self.T('res_lead')}</p></div>
<div class="arch float"><img src="{self.a('UniEra-sparrow-holding-letter.svg')}" alt="Gigi holding an acceptance letter"></div></div></section>
<section style="padding-top:24px"><div class="wrap">{blocks}
<p class="small" style="margin-top:40px">{self.T('res_fine')} <a href="{IG}">Instagram @uniera.llc</a></p></div></section>""")

    def services_page(self):
        def block(i):
            items = "".join(f"<li>{self.T(f'svc{i}_b{k}')}</li>" for k in range(1, 4))
            return (f'<section id="s{i}" class="{"bg-pale" if i % 2 == 0 else ""}"><div class="wrap grid g2"><div class="reveal"><span class="card-num">0{i}</span>'
                    f'<h2>{self.T(f"svc{i}_t")}</h2><p class="lead">{self.T(f"svc{i}_d")}</p></div><ul class="ticks reveal">{items}</ul></div></section>')
        return self.render("services.html", f"{self.t['nav_services']} | UniEra Consulting", self.t["svc_lead"], f"""
<section class="hero small-hero"><div class="blob b2"></div><div class="wrap hero-grid"><div class="reveal in">
<span class="kicker">{self.T('nav_services')}</span><h1>{self.T('sv_h1')}</h1><p class="lead">{self.T('svc_lead')}</p></div>
<div class="arch float"><img src="{self.a('UniEra-sparrow-reading.svg')}" alt="Gigi reading"></div></div></section>
{''.join(block(i) for i in range(1, 9))}
<section class="bg-black"><div class="wrap grid g2" style="align-items:center"><div class="reveal"><h2>{self.T('sv_lang_h')}</h2><p>{self.T('sv_lang_p')}</p></div>
<div class="pills reveal">{''.join(f'<span class="pill-dark">{n}</span>' for _, n in LANGS)}</div></div></section>
<section class="bg-red"><div class="wrap center"><h2>{self.T('sv_cta_h')}</h2><p class="lead" style="margin:0 auto 24px">{self.T('sv_cta_p')}</p>
<a class="btn light" href="contact.html">{self.T('nav_contact')}</a></div></section>""")

    def about_page(self):
        vals = "".join(f'<div class="val reveal"><span class="card-num">0{i}</span><h3>{self.T(f"ab_v{i}_t")}</h3><p>{self.T(f"ab_v{i}_d")}</p></div>' for i in range(1, 7))
        return self.render("about.html", f"{self.t['nav_about']} | UniEra Consulting", self.t["ab_lead"], f"""
<section class="bg-black about-hero"><div class="blob b1 dark"></div><div class="wrap"><span class="kicker">{self.T('ab_kicker')}</span>
<h1 class="mega reveal in">{self.T('ab_h1')}</h1><p class="lead reveal in">{self.T('ab_lead')}</p></div></section>

<section class="manifesto"><div class="wrap">
<p class="m-line reveal"><span class="red">{self.T('ab_m1')}</span> {self.T('ab_m2')}</p>
<p class="m-line reveal"><span class="red">{self.T('ab_m3')}</span> {self.T('ab_m4')}</p>
<p class="m-line reveal">{self.T('ab_m5')}</p></div></section>

<section class="bg-red"><div class="wrap grid g2"><div class="reveal"><span class="kicker">{self.T('ab_mission_k')}</span><h2>{self.T('ab_mission')}</h2></div>
<div class="reveal"><span class="kicker">{self.T('ab_vision_k')}</span><h2>{self.T('ab_vision')}</h2></div></div></section>

<section><div class="wrap grid g2"><div class="reveal"><span class="kicker">{self.T('ab_story_k')}</span><h2>{self.T('ab_story_h')}</h2>
<img class="float" src="{self.a('UniEra-sparrow-front-waving.svg')}" alt="Gigi waving" style="max-width:240px;margin-top:20px;background:#F2C4C4;border-radius:200px 200px 0 0;padding:24px 20px 0"></div>
<div class="reveal"><p class="lead">{self.T('ab_story_p1')}</p><p>{self.T('ab_story_p2')}</p></div></div></section>

<section class="bg-black"><div class="wrap"><span class="kicker">{self.T('ab_team_k')}</span><h2 class="reveal">{self.T('ab_team_h')}</h2></div>
{self.logos().replace('class="marquee"', 'class="marquee dark"')}<div class="wrap"><p class="lead reveal" style="margin-top:24px">{self.T('ab_team_p')}</p></div></section>

<section class="bg-pale"><div class="wrap"><span class="kicker">{self.T('ab_vals_k')}</span><h2 class="reveal">{self.T('ab_vals_h')}</h2>
<div class="grid g3 vals" style="margin-top:32px">{vals}</div></div></section>

<section class="bg-red"><div class="wrap center"><h2>{self.T('cta_h2')}</h2><p class="lead" style="margin:0 auto 24px">{self.T('cta_lead')}</p>
<a class="btn light" href="contact.html">{self.T('cta_btn')}</a></div></section>""")

    def contact_page(self):
        key = CFG.get("form_access_key", "")
        opt = lambda ks: "".join(f"<option>{self.T(k)}</option>" for k in ks)
        langs = "".join(f"<option{' selected' if c == self.lang else ''}>{n}</option>" for c, n in LANGS)
        msgs = json.dumps({k: self.t[k].replace("{EMAIL}", EMAIL) for k in ("f_ok", "f_err", "f_missing", "f_send", "f_sending")}, ensure_ascii=False)
        return self.render("contact.html", f"{self.t['nav_contact']} | UniEra Consulting", self.t["ct_lead"], f"""
<section class="hero small-hero"><div class="blob b2"></div><div class="wrap hero-grid"><div class="reveal in">
<span class="kicker">{self.T('nav_contact')}</span><h1>{self.T('ct_h1')}</h1><p class="lead">{self.T('ct_lead')}</p>
<p>{self.T('ct_other')}</p></div>
<div class="arch float"><img src="{self.a('UniEra-sparrow-delivering-letter.svg')}" alt="Gigi delivering a letter"></div></div></section>
<section style="padding-top:48px"><div class="wrap" style="max-width:820px">
<form class="contact" id="contact" novalidate data-key="{esc(key)}" data-email="{EMAIL}" data-msgs='{esc(msgs)}'>
<input type="hidden" name="subject" value="Website message (theuniera.com)">
<input type="hidden" name="from_name" value="UniEra website">
<input type="hidden" name="page language" value="{self.lang}">
<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off">
<div><label for="who">{self.T('f_who')}</label><select id="who" name="I am a" required><option value="">{self.T('f_choose')}</option>
{opt(['f_student', 'f_parent', 'f_school', 'f_job', 'f_other'])}</select></div>
<div class="row2"><div><label for="name">{self.T('f_name')}</label><input id="name" name="name" required autocomplete="name"></div>
<div><label for="email">{self.T('f_email')}</label><input id="email" name="email" type="email" required autocomplete="email"></div></div>
<div class="row2"><div><label for="phone">{self.T('f_phone')}</label><input id="phone" name="phone" autocomplete="tel"></div>
<div><label for="country">{self.T('f_country')}</label><input id="country" name="country" autocomplete="country-name"></div></div>
<div class="row2"><div><label for="interest">{self.T('f_interest')}</label><select id="interest" name="interested in">{opt([f'f_i{i}' for i in range(1, 7)])}</select></div>
<div><label for="plang">{self.T('f_lang')}</label><select id="plang" name="preferred language">{langs}</select></div></div>
<div><label for="start">{self.T('f_start')}</label><input id="start" name="start year" inputmode="numeric"></div>
<div><label for="message">{self.T('f_msg')}</label><textarea id="message" name="message" required></textarea></div>
<label class="check"><input type="checkbox" id="agree" required> <span>{self.T('f_agree')} (<a href="{self.base}privacy.html">{self.T('foot_privacy')}</a>)</span></label>
<p class="small">{self.T('f_nosens')}</p>
<div><button class="btn" type="submit">{self.T('f_send')}</button></div>
<div class="form-msg" id="form-msg" role="status"></div></form></div></section>""")


def privacy_page():
    p = Page("en")
    body = (SRC / "privacy.html").read_text(encoding="utf-8").replace("{ADDRESS}", ADDRESS).replace("{EMAIL}", EMAIL).replace("{PHONE}", PHONE)
    return p.render("privacy.html", "Privacy policy | UniEra Consulting", "How UniEra LLC collects, uses and protects your information.",
                    f'<section><div class="wrap legal">{body}</div></section>')


def main():
    OUT.mkdir(exist_ok=True)
    for f in ("site.css", "site.js"):
        shutil.copy(SRC / f, OUT / f)
    for lang, _ in LANGS:
        d = OUT if lang == "en" else OUT / lang
        d.mkdir(exist_ok=True)
        p = Page(lang)
        for name, fn in [("index.html", p.home_page), ("results.html", p.results_page), ("services.html", p.services_page),
                         ("about.html", p.about_page), ("contact.html", p.contact_page)]:
            (d / name).write_text(fn(), encoding="utf-8")
        if lang != "en":                                      # one privacy policy (English is the official version)
            (d / "privacy.html").write_text('<!DOCTYPE html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=../privacy.html">', encoding="utf-8")
    (OUT / "privacy.html").write_text(privacy_page(), encoding="utf-8")
    for old, new in {"about/company": "about.html", "about/whyus": "about.html", "about/culture": "about.html",
                     "about/locations": "about.html", "services/bmp": "services.html#s5",
                     "services/esl": "services.html", "services/professional-career": "services.html#s8",
                     "careers": "contact.html", "privacy": "privacy.html", "contact": "contact.html"}.items():
        d = OUT / old
        d.mkdir(parents=True, exist_ok=True)
        depth = "../" * (old.count("/") + 1)
        (d / "index.html").write_text(f'<!DOCTYPE html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url={depth}{new}">'
                                      f'<link rel="canonical" href="https://theuniera.com/{new}"><a href="{depth}{new}">Continue</a>', encoding="utf-8")
    cname = OUT / "CNAME"
    if CFG.get("domain"):
        cname.write_text(CFG["domain"] + "\n", encoding="utf-8")
    elif cname.exists():
        cname.unlink()
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    (OUT / "maptest.html").unlink(missing_ok=True)
    print("built", [l for l, _ in LANGS])


if __name__ == "__main__":
    main()
