"""Builds theuniera.com into ../docs (GitHub Pages serves that folder).

Facts come from the old site (archived 2026-12-30) and UniEra's own public Instagram posts. Students appear by
first name and school only, as UniEra already posted them; university names are plain text (no logos/crests).
Run:  python src/build.py
"""
import html
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs"
CFG = json.loads((ROOT / "src" / "config.json").read_text(encoding="utf-8"))

ADDRESS = "8 E Randolph Street, Apt 1206, Chicago, IL 60601, USA"
EMAIL = "corporate@theuniera.com"
PHONE = "+1 (812) 955 9084"
IG = "https://www.instagram.com/uniera.llc/"

NAV = [("index.html", "Home"), ("results.html", "Results"), ("services.html", "Services"),
       ("about.html", "About"), ("contact.html", "Contact")]

# Acceptances: from UniEra's own Instagram posts (first names only). Link = the public post.
RESULTS = [
    ("2026", "Javid", "Cornell University", "", "https://www.instagram.com/p/DheqlSihVCP/"),
    ("2026", "Salman", "Harvard University", "", "https://www.instagram.com/p/DhcUEmKRakj/"),
    ("2026", "Ramiz", "Columbia University", "", "https://www.instagram.com/p/DWft2qGjr3-/"),
    ("2026", "Eljan", "UC Berkeley", "Political Science; one of the first Azerbaijani students admitted there",
     "https://www.instagram.com/p/DWZXpzRDgsF/"),
    ("2026", "Fariz", "University of Chicago", "", "https://www.instagram.com/p/DXv10eeiKwI/"),
    ("2026", "Raul", "University of Hong Kong", "", "https://www.instagram.com/p/DY45D6PDkAL/"),
    ("2026", "Ramiz", "University of Miami", "President's Scholarship worth $100,000",
     "https://www.instagram.com/p/DV_iZ_iiCoT/"),
    ("2026", "Tural", "Top universities in China and Europe", "100% scholarship",
     "https://www.instagram.com/p/DZ0Puy-Dr4o/"),
    ("2026", "Aydan", "Several top universities, including the University of Edinburgh", "",
     "https://www.instagram.com/p/DY2gsSWjq7V/"),
    ("2025", "Sadig", "Stanford University", "", "https://www.instagram.com/p/DFI6tihSpdS/"),
    ("2025", "Giorgi", "Multiple universities", "$740,000 in scholarships in total",
     "https://www.instagram.com/p/DIev1bWuUOW/"),
    ("2025", "Ayan", "Vanderbilt University", "Full scholarship", "https://www.instagram.com/p/DKcs7jsuV4c/"),
    ("2025", "Elmar", "Multiple universities", "More than $104,000 in scholarships",
     "https://www.instagram.com/p/DKcsWF9uJFj/"),
    ("2025", "Omar", "University of Rochester and NC State", "Two full scholarships",
     "https://www.instagram.com/p/DJU2GHzumB0/"),
    ("2025", "Adnan", "New York University", "", "https://www.instagram.com/p/DGXVwN8uaOO/"),
    ("2025", "Asmar", "UC Berkeley", "", "https://www.instagram.com/p/DF0ZmVDOVYJ/"),
    ("2025", "Sara", "Cornell University", "Sophomore-year admission", "https://www.instagram.com/p/DL42DgZOl6I/"),
    ("2025", "Samir", "University of Washington", "", "https://www.instagram.com/p/DJCOf0uuTR6/"),
]
FIRMS = ["BCG", "Bank of America", "EY", "Deloitte", "KPMG", "Salesforce", "Google", "Accenture"]
COUNTRIES = ["Azerbaijan", "Kazakhstan", "Kyrgyzstan", "Uzbekistan", "Georgia", "Türkiye", "Ukraine", "India",
             "United Arab Emirates", "Saudi Arabia", "United States"]
STEPS = [("Initial consultation", "We learn your goals, grades, interests and budget, and tell you honestly where you stand."),
         ("Document gathering", "Transcripts, test scores, recommenders: we build a checklist and keep it on track."),
         ("Country, university and major selection", "A tailored list matched to your profile, career plans and finances."),
         ("Career conversations", "Talk with professionals already working in the field you're aiming for."),
         ("Financial aid and final submission", "Scholarship and aid applications, then a final check of every document."),
         ("Admission decisions", "We help you compare offers and choose, and stay with you through enrolment.")]


def esc(s):
    return html.escape(s, quote=True)


def page(name, title, desc, body):
    nav = "".join(f'<a href="{h}"{" class=on" if h == name else ""}>{t}</a>' for h, t in NAV)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="https://theuniera.com/{'' if name == 'index.html' else name}">
<link rel="icon" href="assets/favicon.png"><link rel="stylesheet" href="site.css">
</head><body>
<header class="site-head"><div class="wrap">
<a class="logo" href="index.html" aria-label="UniEra Consulting home"><img src="assets/UniEra-signature-red-black.svg" alt="UniEra Consulting"></a>
<button class="menu-btn" aria-label="Menu" onclick="document.querySelector('.nav').classList.toggle('open')">&#9776;</button>
<nav class="nav">{nav}<a class="btn" href="contact.html">Start here</a></nav>
</div></header>
<main>{body}</main>
<footer class="site-foot"><div class="wrap"><div class="cols">
<div><img src="assets/UniEra-signature-white-red-for-dark-backgrounds.svg" alt="UniEra Consulting" style="width:180px;margin-bottom:18px">
<p>Education and career consulting for students who want to study at top universities abroad.</p></div>
<div><strong style="color:#fff">Contact</strong><p><a href="mailto:{EMAIL}">{EMAIL}</a><br>{PHONE}<br>
<a href="{IG}">Instagram @uniera.llc</a></p></div>
<div><strong style="color:#fff">Office</strong><p>UniEra LLC<br>{ADDRESS}</p></div>
</div><div class="fine">&copy; 2026 UniEra LLC &middot; <a href="privacy.html">Privacy policy</a> &middot;
No consultant can guarantee admission, scholarships or visas; results depend on each student.</div></div></footer>
</body></html>"""


def tickets(rows):
    return "".join(f"""<div class="ticket"><span class="tag">Accepted &middot; {y}</span>
<div class="who">{esc(n)}</div><div class="where">{esc(u)}</div>{f'<div class="note">{esc(note)}</div>' if note else ''}
<p style="margin:12px 0 0"><a href="{l}" target="_blank" rel="noopener">See the post &rarr;</a></p></div>""" for y, n, u, note, l in rows)


def home():
    return page("index.html", "UniEra Consulting | Study at top universities abroad",
                "UniEra helps students from Azerbaijan, Central Asia and beyond get into top universities in the US, UK, Europe and Asia.",
                f"""
<section class="hero"><div class="wrap"><div>
<span class="kicker">The new era in study abroad</span>
<h1>From your city to the world's top universities.</h1>
<p class="lead">UniEra is a boutique, AI-based admissions consultancy. Our team are former international students who now work at firms like BCG, Google, EY and Bank of America, and we guide you through every step of applying abroad.</p>
<div class="cta"><a class="btn" href="contact.html">Book a free first conversation</a><a class="btn ghost" href="results.html">See our results</a></div>
</div><div class="arch"><img src="assets/UniEra-sparrow-graduation.svg" alt="Gigi, the UniEra sparrow, in a graduation cap"></div></div></section>

<section><div class="wrap">
<span class="kicker">Recent acceptances</span>
<div style="display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap">
<h2 style="max-width:700px">Our students are going to Harvard, Cornell, Columbia, Stanford and more.</h2>
<a class="btn ghost" href="results.html">All results</a></div>
<hr class="headline-rule">
<div class="grid g3">{tickets(RESULTS[:6])}</div></div></section>

<section class="bg-red"><div class="wrap grid g3" style="align-items:center">
<div><span class="num" style="color:#fff">$740,000</span><p>in scholarships won by one student, Giorgi, in 2025</p></div>
<div><span class="num" style="color:#fff">$100,000</span><p>President's Scholarship for Ramiz at the University of Miami</p></div>
<div><span class="num" style="color:#fff">4 regions</span><p>acceptances across the US, the UK, Europe and Asia</p></div>
</div></section>

<section class="bg-pale"><div class="wrap">
<span class="kicker">How it works</span><h2>Six steps, one team with you the whole way.</h2>
<div class="steps" style="margin-top:32px">{''.join(f'<div class="step"><div><h3>{esc(a)}</h3><p>{esc(b)}</p></div></div>' for a, b in STEPS)}</div>
</div></section>

<section><div class="wrap">
<span class="kicker">What we do</span><h2>Services</h2>
<div class="grid g3" style="margin-top:28px">
<div class="card"><h3>University applications</h3><p>Bachelor's, master's and PhD applications: university and major selection, essays and letters, documents and financial aid.</p><a href="services.html#applications">Learn more &rarr;</a></div>
<div class="card"><h3>English (ESL) pathways</h3><p>Support for English-language programs and test preparation routes into universities in the USA, Canada, Australia and the UK.</p><a href="services.html#esl">Learn more &rarr;</a></div>
<div class="card"><h3>Career consulting</h3><p>CVs, cover letters, interview preparation and career coaching from professionals at leading firms.</p><a href="services.html#career">Learn more &rarr;</a></div>
</div></div></section>

<section class="bg-black"><div class="wrap grid g2" style="align-items:center">
<div><span class="kicker">Who guides you</span><h2>Mentors who've done it themselves.</h2>
<p>Our founders were international students too. Today our team members have worked at:</p>
<div class="pills" style="margin-top:18px">{''.join(f'<span style="background:transparent;color:#fff;border-color:#5a4d53">{f}</span>' for f in FIRMS)}</div></div>
<div style="text-align:center"><img src="assets/UniEra-sparrow-reading.svg" alt="Gigi reading" style="max-width:300px;margin:0 auto"></div>
</div></section>

<section class="bg-pale"><div class="wrap" style="text-align:center">
<img src="assets/UniEra-sparrow-delivering-letter.svg" alt="Gigi delivering a letter" style="width:180px;margin:0 auto 20px">
<h2>Ready to enter the UniEra?</h2><p class="lead" style="margin:0 auto 24px">Tell us about yourself and a team member will reply personally.</p>
<a class="btn" href="contact.html">Send us a message</a></div></section>""")


def results():
    years = {}
    for r in RESULTS:
        years.setdefault(r[0], []).append(r)
    blocks = "".join(f'<h2 style="margin-top:48px">Class of {y}</h2><hr class="headline-rule"><div class="grid g3">{tickets(rows)}</div>'
                     for y, rows in years.items())
    return page("results.html", "Results | UniEra Consulting",
                "Acceptances and scholarships earned by UniEra students at top universities worldwide.",
                f"""<section class="hero" style="padding-bottom:64px"><div class="wrap"><div>
<span class="kicker">Results</span><h1>Real students. Real acceptances.</h1>
<p class="lead">A selection of acceptances and scholarships our students shared with us and that we celebrated publicly on Instagram. Every one is the student's own hard work.</p></div>
<div class="arch"><img src="assets/UniEra-sparrow-holding-letter.svg" alt="Gigi holding an acceptance letter"></div></div></section>
<section style="padding-top:24px"><div class="wrap">{blocks}
<p class="small" style="margin-top:40px">University names are listed for information only; UniEra isn't affiliated with or endorsed by these universities. Past results don't guarantee future admissions.
More on <a href="{IG}">Instagram @uniera.llc</a>.</p></div></section>""")


def services():
    return page("services.html", "Services | UniEra Consulting",
                "University application support, ESL pathways and career consulting from UniEra.",
                f"""<section class="hero" style="padding-bottom:64px"><div class="wrap"><div>
<span class="kicker">Services</span><h1>Support for every step, from first idea to first job.</h1></div>
<div class="arch"><img src="assets/UniEra-sparrow-reading.svg" alt="Gigi reading"></div></div></section>

<section id="applications"><div class="wrap grid g2">
<div><span class="kicker">Bachelor's, master's, PhD</span><h2>University application support</h2>
<p>We research, plan and guide you through the whole application. Our selection method matches you with universities and programs that fit your goals, profile and budget, and we work with each student to look for strong financial aid.</p></div>
<ul class="ticks"><li>Country, university and major selection</li><li>Support with key essays and letters (your words, our feedback)</li>
<li>Document gathering and checklists</li><li>Career, major and faculty advice</li><li>Financial aid and scholarship applications</li><li>Comparing offers and choosing</li></ul>
</div></section>

<section id="esl" class="bg-pale"><div class="wrap grid g2">
<div><span class="kicker">English as a second language</span><h2>ESL pathways</h2>
<p>A tailored route for students whose next step is an English-language program, with university and major selection built around your needs.</p>
<div class="pills" style="margin-top:18px"><span>USA</span><span>Canada</span><span>Australia</span><span>UK</span></div></div>
<ul class="ticks"><li>Feedback on personal statements and essays</li><li>Recommendation letter guidance</li><li>Gathering the right documents</li><li>Advice on the right university for you</li></ul>
</div></section>

<section id="career"><div class="wrap grid g2">
<div><span class="kicker">Professional career consultation</span><h2>Career consulting</h2>
<p>Stand out in the job market with guidance from professionals who have worked at {', '.join(FIRMS[:6])} and more.</p></div>
<ul class="ticks"><li>CV and cover letter feedback</li><li>Interview preparation</li><li>Career coaching</li><li>Conversations with industry professionals</li></ul>
</div></section>

<section class="bg-red"><div class="wrap" style="text-align:center"><h2>Not sure which service fits?</h2>
<p class="lead" style="margin:0 auto 24px">Send us a message and we'll suggest the best next step. No pressure.</p>
<a class="btn light" href="contact.html">Contact us</a></div></section>""")


def about():
    return page("about.html", "About | UniEra Consulting",
                "UniEra was founded in Chicago by former international students to open doors to top universities.",
                f"""<section class="hero" style="padding-bottom:64px"><div class="wrap"><div>
<span class="kicker">About UniEra</span><h1>Founded by former international students, for the next ones.</h1>
<p class="lead">UniEra LLC is based in Chicago, Illinois. Our founders came from countries where studying abroad felt out of reach, found their way, and built UniEra so others could do the same.</p></div>
<div class="arch"><img src="assets/UniEra-sparrow-front-waving.svg" alt="Gigi waving"></div></div></section>

<section><div class="wrap grid g2">
<div><span class="kicker">Mission</span><h2>The best application experience for students around the world.</h2></div>
<div><span class="kicker">Vision</span><h2>The go-to platform for every student who wants to study abroad.</h2></div>
</div></section>

<section class="bg-pale"><div class="wrap grid g2">
<div><span class="kicker">Our story</span><h2>A new chapter</h2></div>
<div><p>UniEra was formed by a merger of several study abroad agencies, bringing together years of experience in the field. Our team are young professionals and former students from the United States, Türkiye, Singapore, Azerbaijan, Kazakhstan, the UAE and Kyrgyzstan.</p>
<p>We know the financial side of studying abroad is hard, so we work with each student individually to look for strong financial aid and scholarships.</p></div>
</div></section>

<section><div class="wrap"><span class="kicker">Our values</span><h2>How we work</h2>
<div class="grid g3" style="margin-top:28px">
{''.join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in [
 ("Transparency", "Open, honest communication through the whole process, including what we can't promise."),
 ("A personal approach", "Every student gets individual attention and a plan built around their goals."),
 ("Mutual respect", "Respect and responsibility shape how we work with students, families and partners."),
 ("Excellence", "The highest quality of support at every step."),
 ("Integrity", "Your application stays yours. We guide and give feedback; we never write it for you."),
 ("Honesty about results", "No one can guarantee admission, scholarships or visas, and we never will.")])}
</div></div></section>

<section class="bg-black"><div class="wrap"><span class="kicker">Where we work</span><h2>Students from many countries</h2>
<div class="pills" style="margin-top:20px">{''.join(f'<span style="background:transparent;color:#fff;border-color:#5a4d53">{c}</span>' for c in COUNTRIES)}</div>
<p style="margin-top:28px">We work remotely with students worldwide. Our registered office is in Chicago: {ADDRESS}.</p></div></section>""")


def contact():
    key = CFG.get("form_access_key", "")
    return page("contact.html", "Contact | UniEra Consulting",
                "Send UniEra a message about university applications, ESL or career consulting.",
                f"""<section class="hero" style="padding-bottom:40px"><div class="wrap"><div>
<span class="kicker">Contact</span><h1>Begin your journey here.</h1>
<p class="lead">Tell us a little about yourself. A team member reads every message and replies to you personally.</p>
<p>Prefer another way? Email <a href="mailto:{EMAIL}">{EMAIL}</a>, call {PHONE}, or message us on <a href="{IG}">Instagram</a>.</p></div>
<div class="arch"><img src="assets/UniEra-sparrow-delivering-letter.svg" alt="Gigi delivering a letter"></div></div></section>
<section style="padding-top:48px"><div class="wrap" style="max-width:820px">
<form class="contact" id="contact" novalidate>
<input type="hidden" name="access_key" value="{esc(key)}">
<input type="hidden" name="subject" value="Website message (theuniera.com)">
<input type="hidden" name="from_name" value="UniEra website">
<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off">
<div><label for="who">I am a</label><select id="who" name="I am a" required>
<option value="">Choose one</option><option>Student</option><option>Parent or guardian</option>
<option>School or partner organization</option><option>Job applicant</option><option>Other</option></select></div>
<div class="row2"><div><label for="name">Full name</label><input id="name" name="name" required autocomplete="name"></div>
<div><label for="email">Email</label><input id="email" name="email" type="email" required autocomplete="email"></div></div>
<div class="row2"><div><label for="phone">Phone or WhatsApp (optional)</label><input id="phone" name="phone" autocomplete="tel"></div>
<div><label for="country">Country</label><input id="country" name="country" autocomplete="country-name"></div></div>
<div class="row2"><div><label for="interest">Interested in</label><select id="interest" name="interested in">
<option>University applications</option><option>ESL pathway</option><option>Career consulting</option><option>Partnership</option><option>Working at UniEra</option><option>Something else</option></select></div>
<div><label for="start">Planned start year (optional)</label><input id="start" name="start year" inputmode="numeric"></div></div>
<div><label for="message">Your message</label><textarea id="message" name="message" required></textarea></div>
<label class="check"><input type="checkbox" id="agree" required> <span>I agree that UniEra may use these details to reply to me, as described in the <a href="privacy.html">privacy policy</a>. If I'm under 18, a parent or guardian knows I'm writing.</span></label>
<p class="small">Please don't send passwords, passport numbers or payment details here.</p>
<div><button class="btn" type="submit">Send message</button></div>
<div class="form-msg" id="form-msg" role="status"></div>
</form></div></section>
<script>
const f = document.getElementById('contact'), msg = document.getElementById('form-msg');
f.addEventListener('submit', async (e) => {{
  e.preventDefault(); msg.className = 'form-msg';
  if (!f.checkValidity() || !document.getElementById('agree').checked) {{
    msg.textContent = 'Please fill in your name, email and message, and tick the box.'; msg.className = 'form-msg err'; return; }}
  const data = Object.fromEntries(new FormData(f));
  if (!data.access_key) {{
    const body = Object.entries(data).filter(([k]) => !['access_key','subject','from_name','botcheck'].includes(k)).map(([k,v]) => k + ': ' + v).join('\\n');
    location.href = 'mailto:{EMAIL}?subject=' + encodeURIComponent('Website message') + '&body=' + encodeURIComponent(body); return; }}
  const b = f.querySelector('button'); b.disabled = true; b.textContent = 'Sending...';
  try {{
    const r = await fetch('https://api.web3forms.com/submit', {{method: 'POST', headers: {{'Content-Type': 'application/json', Accept: 'application/json'}}, body: JSON.stringify(data)}});
    const j = await r.json();
    if (j.success) {{ f.reset(); msg.textContent = 'Thank you! Your message reached our team. We\\'ll reply personally soon.'; msg.className = 'form-msg ok'; }}
    else throw new Error();
  }} catch (_) {{ msg.innerHTML = 'Sorry, that didn\\'t send. Please email us at <a href="mailto:{EMAIL}">{EMAIL}</a>.'; msg.className = 'form-msg err'; }}
  b.disabled = false; b.textContent = 'Send message';
}});
</script>""")


def privacy():
    body = (ROOT / "src" / "privacy.html").read_text(encoding="utf-8").replace("{ADDRESS}", ADDRESS).replace("{EMAIL}", EMAIL).replace("{PHONE}", PHONE)
    return page("privacy.html", "Privacy policy | UniEra Consulting", "How UniEra LLC collects, uses and protects your information.",
                f'<section><div class="wrap legal">{body}</div></section>')


def main():
    OUT.mkdir(exist_ok=True)
    shutil.copy(ROOT / "src" / "site.css", OUT / "site.css")
    for name, fn in [("index.html", home), ("results.html", results), ("services.html", services),
                     ("about.html", about), ("contact.html", contact), ("privacy.html", privacy)]:
        (OUT / name).write_text(fn(), encoding="utf-8")
    # Old URLs keep working.
    for old, new in {"about/company": "about.html", "about/whyus": "about.html", "about/culture": "about.html",
                     "about/locations": "about.html", "services/bmp": "services.html#applications",
                     "services/esl": "services.html#esl", "services/professional-career": "services.html#career",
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
    print("built", sorted(p.name for p in OUT.glob("*.html")))


if __name__ == "__main__":
    main()
