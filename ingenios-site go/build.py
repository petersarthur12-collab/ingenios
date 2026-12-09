# -*- coding: utf-8 -*-
"""Génération du site INGENIOS (FR + EN) — gabarits communs aux deux langues."""
import posixpath
import generate as g
import content as c

FR_ROOT_TO_EN = {  # nom fichier racine FR -> nom fichier racine EN
    "index.html": "index.html",
    "a-propos.html": "about.html",
    "realisations.html": "works.html",
    "actualites.html": "insights.html",
    "contact.html": "contact.html",
}

def ll_root(fr_file):
    en_file = FR_ROOT_TO_EN[fr_file]
    return {"fr": fr_file, "en": f"en/{en_file}"}

def ll_en(en_file, fr_target):
    return {"fr": f"../{fr_target}", "en": en_file}

def rel(frm, to):
    """Lien relatif entre deux pages (chemins depuis la racine du site)."""
    return posixpath.relpath(to, posixpath.dirname(frm) or ".")

def depth_base(path):
    return "../" * path.count("/")

def ll(frm, fr_target, en_target):
    return {"fr": rel(frm, fr_target), "en": rel(frm, en_target)}


# ---------------------------------------------------------------- DONNÉES COMMUNES FR/EN
def pole_entries(lang):
    """Liste uniforme des pôles et de leurs rubriques (ordre d'affichage), pour FR et EN."""
    out = []
    if lang == "fr":
        for p in c.POLES:
            items = []
            if p is c.POLE1:
                a = c.AUDIT_PAGE_FR
                items.append(dict(slug=a["slug"], title=a["title"], desc=a["desc"], icon="audit"))
            for slug, title, icon, desc, bullets in p["services"]:
                items.append(dict(slug=slug, title=title, desc=desc, icon=icon, bullets=bullets))
            cats = [dict(slug=s, title=t, desc=d, bullets=b, icon="audit") for s, t, d, b in p["categories"]]
            out.append(dict(folder=p["slug"], hub=f"{p['slug']}/index.html", css=p["css"], icon=p["icon"], name=p["name"],
                            tagline=p["tagline"], intro=p["intro"], items=items, cats=cats, has_audit=p is c.POLE1))
    else:
        for p in c.EN_POLES:
            items = []
            if p["audit"]:
                a = p["audit"]
                items.append(dict(slug=a["slug"], title=a["title"], desc=a["desc"], icon="audit"))
            for s in p["services"]:
                items.append(dict(slug=s["slug"], title=s["title"], desc=s["desc"], icon=s["icon"], bullets=s["bullets"]))
            cats = [dict(slug=s["slug"], title=s["title"], desc=s["desc"], bullets=s["bullets"], icon="audit") for s in p["categories"]]
            out.append(dict(folder=p["folder"], hub=f"en/{p['hub']}", css=p["css"], icon=p["icon"], name=p["name"],
                            tagline=p["tagline"], intro=p["intro"], items=items, cats=cats, has_audit=bool(p["audit"])))
    return out

ENTRIES = {"fr": pole_entries("fr"), "en": pole_entries("en")}

def page_path(lang, i, slug):
    """Chemin (depuis la racine du site) d'une sous-page d'un pôle."""
    folder = ENTRIES[lang][i]["folder"]
    return f"{folder}/{slug}.html" if lang == "fr" else f"en/{folder}/{slug}.html"

def counterpart(lang, i, slug):
    """Équivalent dans l'autre langue de la sous-page (pôle i, slug)."""
    if lang == "fr":
        if slug == "audit":
            return page_path("en", i, "audit")
        for s in list(c.EN_POLES[i]["categories"]) + list(c.EN_POLES[i]["services"]):
            if s["fr_slug"] == slug:
                return page_path("en", i, s["slug"])
    else:
        for s in list(c.EN_POLES[i]["categories"]) + list(c.EN_POLES[i]["services"]):
            if s["slug"] == slug:
                return page_path("fr", i, s["fr_slug"])
        if slug == "audit":
            return page_path("fr", i, "audit")
    raise KeyError((lang, i, slug))

def hub_counterpart(lang, i):
    return ENTRIES["en" if lang == "fr" else "fr"][i]["hub"]

def pole_ico(p):
    """Icône du pôle ; l'Audit utilise l'émoji 📚 (bibliothèque) à la place de la balance."""
    if p["icon"] == "audit":
        return '<div class="ico ico-emoji" aria-hidden="true">📚</div>'
    return f'<div class="ico">{g.ICONS[p["icon"]]}</div>'


# ---------------------------------------------------------------- TEXTES COMMUNS (FR / EN)
T = {
 "fr": dict(
    home="Accueil", discover="Découvrir", more="En savoir plus",
    hero_h1="Innovation, expertise et transformation au service des organisations.",
    hero_lead="<strong>INGENIOS</strong> accompagne les entreprises et les institutions dans l'amélioration de leur fonctionnement, de l'audit de leur organisation jusqu'à leur transformation numérique.",
    hero_btn1="Découvrir nos domaines d'expertise", hero_btn2="Nous contacter",
    poles_h="Domaines d'expertise", poles_p="Trois domaines d'expertise complémentaires pour répondre à chaque étape de la vie de votre organisation.",
    about_h="À propos",
    about_p="INGENIOS est une structure d'expertise et de conseils, spécialisée dans l'accompagnement des organisations dans l'optimisation de leur fonctionnement et l'augmentation de leur productivité. À la croisée de l'Expertise Juridique, du Développement RH, de l'Administration et de l'Innovation Technologique, nous apportons une expertise adaptée aux réalités de chaque structure.",
    facts=[("Nos domaines", "Audit, assistance et conseils, technologie et Healthcare"),
           ("Notre métier", "Expertise Juridique et RH, Innovation Technologique et Santé"),
           ("Nos interlocuteurs", "Entreprises, institutions et ONG"), ("Implantation", "Tokoin, Lomé, TOGO")],
    appr_h="Notre approche", appr_p="Quatre engagements qui guident chacune de nos missions.",
    steps=[("check", "Expertise", "Analyser. Comprendre. Conseiller.<br>Une expertise pluridisciplinaire au service de vos enjeux."),
           ("data", "Innovation", "Des outils, méthodes et solutions numériques conçus pour simplifier les processus et renforcer l'efficacité de vos équipes."),
           ("users", "Accompagnement", "Un interlocuteur présent de l'analyse à la mise en œuvre, au plus près de vos équipes."),
           ("chart", "Impact", "Des diagnostics minutieux et des recommandations concrètes, jugés à leur effet sur la performance de votre structure.")],
    trust_h="Ils nous font confiance", trust_p="Quelques repères sur nos interventions récentes.",
    stats=[("12+", "ans d'expérience cumulée"), ("3", "domaines d'expertise intégrés"), ("2", "pays d'intervention (Togo, Bénin)"), ("360°", "accompagnement, de l'audit au digital")],
    trust_btn="Voir nos réalisations",
    cta_h="Vous avez un projet ? Construisons la solution ensemble.", cta_p="Décrivez-nous votre besoin : nous revenons vers vous rapidement pour en discuter.", cta_btn="Parlons de votre projet",
    # pages pôle
    svc_h="Nos prestations", svc_p_audit="De l'audit à la représentation, notre équipe intervient sur l'ensemble du cycle RH, juridique et organisationnel.",
    svc_p_other="Un accompagnement complet, du cadrage stratégique à la mise en œuvre opérationnelle.",
    talk="Parler de mon projet", hub_cta_h="Un besoin dans ce domaine ?", hub_cta_p="Décrivez-nous votre contexte : notre équipe revient vers vous rapidement.",
    audit_h="Nos catégories d'audit",
    approach_h="Notre approche", approach_p="Nos équipes interviennent avec méthode et pragmatisme, en s'appuyant sur une connaissance fine des réalités opérationnelles, juridiques et humaines de votre organisation.",
    what_h="Ce que nous faisons", quote="Demander un devis",
    d_cta_h="Discutons de votre besoin", d_cta_p="Un échange de 20 minutes suffit pour cadrer votre demande.",
 ),
 "en": dict(
    home="Home", discover="Discover", more="Learn more",
    hero_h1="Innovation, expertise and transformation for high-performing organisations.",
    hero_lead="<strong>INGENIOS</strong> helps businesses and institutions improve how they operate — from organisational audit through to digital transformation.",
    hero_btn1="Explore our practices", hero_btn2="Contact us",
    poles_h="Areas of expertise", poles_p="Three complementary practices to support every stage of your organisation's growth.",
    about_h="About",
    about_p="INGENIOS is an advisory firm that helps organisations optimise how they operate and increase their productivity. At the crossroads of legal expertise, HR development, administration and technology innovation, we deliver expertise tailored to the realities of each organisation.",
    facts=[("Our areas of expertise", "Audit, assistance & advisory, technology and Healthcare"),
           ("Our core business", "Legal & HR expertise, Technology & Health innovation"),
           ("Who we serve", "Businesses, institutions and NGOs"), ("Based in", "Tokoin, Lomé, TOGO")],
    appr_h="Our approach", appr_p="Four commitments that guide each of our engagements.",
    steps=[("check", "Expertise", "Analyse. Understand. Advise.<br>Multidisciplinary expertise serving your challenges."),
           ("data", "Innovation", "Digital tools, methods and solutions designed to simplify processes and strengthen your teams' efficiency."),
           ("users", "Support", "A dedicated contact from analysis through to implementation, close to your teams."),
           ("chart", "Impact", "Careful diagnostics and practical recommendations, judged by their effect on your organisation's performance.")],
    trust_h="Trusted by our clients", trust_p="A few markers from our recent engagements.",
    stats=[("12+", "years of combined experience"), ("3", "integrated areas of expertise"), ("2", "countries of operation (Togo, Benin)"), ("360°", "support, from audit to digital")],
    trust_btn="See our track record",
    cta_h="Have a project in mind? Let's build the solution together.", cta_p="Tell us about your needs — we'll get back to you quickly.", cta_btn="Let's talk about your project",
    svc_h="Our services", svc_p_audit="From audit to representation, our team covers the full HR, legal and organisational cycle.",
    svc_p_other="Complete support, from strategic framing to operational delivery.",
    talk="Talk about my project", hub_cta_h="Need support in this area?", hub_cta_p="Tell us about your context — our team will get back to you quickly.",
    audit_h="Our audit categories",
    approach_h="Our approach", approach_p="Our teams work with method and pragmatism, drawing on a detailed understanding of the operational, legal and human realities of your organisation.",
    what_h="What we do", quote="Request a quote",
    d_cta_h="Let's discuss your needs", d_cta_p="A 20-minute conversation is enough to frame your request.",
 ),
}
PAGE_T = {"fr": dict(subtitle_hub=None), "en": dict(subtitle_hub=None)}


# ---------------------------------------------------------------- HÉRO : DIAPORAMA (légendes cliquables)
def _slider(lang):
    """Diaporama du héro (accueil) : fondu enchaîné entre les 3 illustrations ; chaque légende renvoie vers son pôle."""
    home = "index.html" if lang == "fr" else "en/index.html"
    ent = ENTRIES[lang]
    if lang == "fr":
        slides = [("hero-audit-conseil.jpg", "Équipe en réunion d'audit analysant des graphiques sur une tablette", "Audit &amp; Conseils", "var(--blue)"),
                  ("hero-cybersecurite.jpg", "Interface numérique de cybersécurité avec cadenas et icônes connectées", "Technologie &amp; Digital", "var(--cyan)"),
                  ("hero-sante-numerique.jpg", "Soignant présentant un dossier médical électronique sur tablette", "Healthcare", "var(--green)")]
        label = "Illustrations de nos trois domaines d'expertise"
        dots = ["Audit et conseils", "Technologie et digital", "Healthcare"]
        go = "Découvrir le domaine : "
    else:
        slides = [("hero-audit-conseil.jpg", "Team in an audit meeting reviewing charts on a tablet", "Audit &amp; Advisory", "var(--blue)"),
                  ("hero-cybersecurite.jpg", "Digital cybersecurity interface with padlock and connected icons", "Technology &amp; Digital", "var(--cyan)"),
                  ("hero-sante-numerique.jpg", "Healthcare worker showing an electronic medical record on a tablet", "Healthcare", "var(--green)")]
        label = "Illustrations of our three practices"
        dots = ["Audit and advisory", "Technology and digital", "Healthcare"]
        go = "Explore the practice: "
    pre = "" if lang == "fr" else "../"
    figs = ""
    for i, (f, alt, cap, col) in enumerate(slides):
        href = rel(home, ent[i]["hub"])
        prio = 'fetchpriority="high"' if i == 0 else 'loading="eager"'
        figs += f"""
        <figure class="slide{' is-active' if i == 0 else ''}">
          <img src="{pre}assets/images/{f}" alt="{alt}" width="720" height="480" {prio}>
          <figcaption><a href="{href}" aria-label="{go}{ent[i]['name'].replace('&', '&amp;')}"><i style="background:{col}"></i>{cap}</a></figcaption>
        </figure>"""
    dts = "".join(f'<button type="button" class="dot{" is-active" if i == 0 else ""}" aria-label="{d}"></button>' for i, d in enumerate(dots))
    return f"""<div class="hero-slider" data-slider role="group" aria-roledescription="carousel" aria-label="{label}">{figs}
        <div class="slider-dots">{dts}</div>
      </div>"""

SLIDERS = {"fr": _slider("fr"), "en": _slider("en")}


# ---------------------------------------------------------------- ACCUEIL (FR + EN)
def build_home(lang):
    L = T[lang]
    home = "index.html" if lang == "fr" else "en/index.html"
    ent = ENTRIES[lang]
    poles_cards = ""
    for i, p in enumerate(ent):
        li = "".join(f'<li><a href="{rel(home, page_path(lang, i, it["slug"]))}">{it["title"]}</a></li>' for it in p["items"])
        poles_cards += f"""
        <article class="pole {p['css']}">
          {pole_ico(p)}
          <h3>{p['name']}</h3>
          <p>{p['tagline']}</p>
          <ul>{li}</ul>
          <a class="more" href="{rel(home, p['hub'])}">{L['discover']}</a>
        </article>"""
    facts = "".join(f'<div class="fact"><dt>{dt}</dt><dd>{dd}</dd></div>' for dt, dd in L["facts"])
    steps = "".join(f'<div class="step">{g.ICONS[ic]}<h3>{h}</h3><p>{p}</p></div>' for ic, h, p in L["steps"])
    stats = "".join(f'<div class="stat"><b>{b}</b><span>{s}</span></div>' for b, s in L["stats"])
    about_href = "a-propos.html" if lang == "fr" else "about.html"
    works_href = "realisations.html" if lang == "fr" else "works.html"
    contact_href = "contact.html"
    body = f"""
  <div class="hero">
    <div class="wrap hero-grid">
      <div>
        <h1>{L['hero_h1']}</h1>
        <p class="lead">{L['hero_lead']}</p>
        <div class="actions">
          <a class="btn btn-primary" href="#poles">{L['hero_btn1']}</a>
          <a class="btn btn-outline js-contact" href="#contact">{L['hero_btn2']}</a>
        </div>
      </div>
      {SLIDERS[lang]}
    </div>
  </div>

  <section id="poles" style="padding-top:24px">
    <div class="wrap">
      <div class="section-head">
        <h2>{L['poles_h']}</h2>
        <p>{L['poles_p']}</p>
      </div>
      <div class="poles-grid">{poles_cards}
      </div>
    </div>
  </section>

  <section class="surface" id="apropos-extrait">
    <div class="wrap about-grid">
      <div>
        <h2>{L['about_h']}</h2>
        <div class="txt"><p>{L['about_p']}</p></div>
        <a class="btn btn-outline" href="{about_href}">{L['more']}</a>
      </div>
      <div class="facts">
        <dl>
          {facts}
        </dl>
      </div>
    </div>
  </section>

  <section class="approach" id="approche">
    <div class="wrap">
      <div class="section-head"><h2>{L['appr_h']}</h2><p>{L['appr_p']}</p></div>
      <div class="approach-grid">
        {steps}
      </div>
    </div>
  </section>

  <section id="realisations-extrait">
    <div class="wrap">
      <div class="section-head"><h2>{L['trust_h']}</h2><p>{L['trust_p']}</p></div>
      <div class="stats-row">
        {stats}
      </div>
      <div style="margin-top:32px"><a class="btn btn-outline" href="{works_href}">{L['trust_btn']}</a></div>
    </div>
  </section>

  <section class="cta" id="contact">
    <div class="wrap">
      <div class="cta-panel">
        <svg class="deco" viewBox="0 0 400 600" fill="none" stroke="#fff" stroke-opacity=".16" stroke-width="2" aria-hidden="true">
          <rect x="120" y="60" width="200" height="200" transform="rotate(45 220 160)"/>
          <rect x="150" y="220" width="200" height="200" transform="rotate(45 250 320)"/>
          <rect x="60" y="300" width="160" height="160" transform="rotate(45 140 380)"/>
        </svg>
        <div>
          <h2>{L['cta_h']}</h2>
          <p>{L['cta_p']}</p>
          <a class="btn js-contact" href="{contact_href}">{L['cta_btn']}</a>
        </div>
      </div>
    </div>
  </section>"""
    if lang == "fr":
        return g.page("fr", "", "Accueil", "INGENIOS — audit, assistance & conseils, technologie et santé numérique.", "accueil", body, ll_root("index.html"))
    return g.page("en", "../", "Home", "INGENIOS — audit, assistance & advisory, technology and digital health.", "accueil", body, ll_en("index.html", "index.html"))


# ---------------------------------------------------------------- HUB DE PÔLE (FR + EN)
def _cta_panel(title, text, btn, href, subject):
    return f"""
  <section class="cta" id="contact">
    <div class="wrap">
      <div class="cta-panel">
        <div><h2>{title}</h2><p>{text}</p>
        <a class="btn js-contact" href="{href}" data-subject="{subject}">{btn}</a></div>
      </div>
    </div>
  </section>"""

def build_hub(lang, i):
    L = T[lang]; P = ENTRIES[lang][i]
    frm = P["hub"]; base = depth_base(frm)
    cards = "".join(f"""
        <article class="service-card">
          <h3>{it['title']}</h3><p>{it['desc']}</p>
          <a class="more" href="{rel(frm, page_path(lang, i, it['slug']))}">{L['discover']}</a>
        </article>""" for it in P["items"])
    sub = L["svc_p_audit"] if P["has_audit"] else L["svc_p_other"]
    body = f"""
  {g.breadcrumb("", [(L['home'], rel(frm, 'index.html' if lang == 'fr' else 'en/index.html')), (P['name'], None)])}
  <div class="page-hero {P['css']}">
    <div class="wrap">
      <h1>{P['name']}</h1>
      <p class="lead">{P['intro']}</p>
      <div class="actions"><a class="btn btn-primary js-contact" href="#contact" data-subject="{P['name']}">{L['talk']}</a></div>
    </div>
  </div>
  <section style="padding-top:8px">
    <div class="wrap">
      <div class="section-head"><h2>{L['svc_h']}</h2><p>{sub}</p></div>
      <div class="cards-grid">{cards}
      </div>
    </div>
  </section>""" + _cta_panel(L["hub_cta_h"], L["hub_cta_p"], L["cta_btn"], rel(frm, "contact.html" if lang == "fr" else "en/contact.html"), P["name"])
    links = ll(frm, ENTRIES["fr"][i]["hub"], ENTRIES["en"][i]["hub"])
    return g.page(lang, base, P["name"], P["tagline"], "expertises", body, links)


# ---------------------------------------------------------------- PAGE « AUDIT » (FR + EN) : sous-chapitre du pôle Audit
def build_audit(lang, i):
    L = T[lang]; P = ENTRIES[lang][i]
    audit = P["items"][0]; frm = page_path(lang, i, "audit"); base = depth_base(frm)
    cards = "".join(f"""
        <article class="service-card">
          <h3>{ct['title']}</h3><p>{ct['desc']}</p>
          <a class="more" href="{rel(frm, page_path(lang, i, ct['slug']))}">{L['discover']}</a>
        </article>""" for ct in P["cats"])
    home = "index.html" if lang == "fr" else "en/index.html"
    body = f"""
  {g.breadcrumb("", [(L['home'], rel(frm, home)), (P['name'], rel(frm, P['hub'])), (audit['title'], None)])}
  <div class="page-hero {P['css']}">
    <div class="wrap">
      <h1>{audit['title']}</h1>
      <p class="lead">{audit['desc']}</p>
      <div class="actions"><a class="btn btn-primary js-contact" href="#contact" data-subject="{audit['title']}">{L['talk']}</a></div>
    </div>
  </div>
  <section style="padding-top:8px">
    <div class="wrap">
      <div class="section-head"><h2>{L['audit_h']}</h2></div>
      <div class="cards-grid">{cards}
      </div>
    </div>
  </section>""" + _cta_panel(L["d_cta_h"], L["d_cta_p"], L["cta_btn"], rel(frm, "contact.html" if lang == "fr" else "en/contact.html"), audit["title"])
    links = ll(frm, page_path("fr", i, "audit"), page_path("en", i, "audit"))
    return g.page(lang, base, audit["title"], audit["desc"], "expertises", body, links)


# ---------------------------------------------------------------- SOUS-PAGE DÉTAIL (FR + EN)
def build_detail(lang, i, item, is_category):
    L = T[lang]; P = ENTRIES[lang][i]
    slug = item["slug"]; title = item["title"]; desc = item["desc"]; bullets = item["bullets"]
    frm = page_path(lang, i, slug); base = depth_base(frm)
    home = "index.html" if lang == "fr" else "en/index.html"
    trail = [(L["home"], rel(frm, home)), (P["name"], rel(frm, P["hub"]))]
    if is_category and P["has_audit"]:
        trail.append((P["items"][0]["title"], rel(frm, page_path(lang, i, "audit"))))
    trail.append((title, None))
    bullets_html = "".join(f"<li>{b}</li>" for b in bullets)
    body = f"""
  {g.breadcrumb("", trail)}
  <div class="page-hero {P['css']}">
    <div class="wrap">
      <h1>{title}</h1>
      <p class="lead">{desc}</p>
      <div class="actions"><a class="btn btn-primary js-contact" href="#contact" data-subject="{title}">{L['talk']}</a></div>
    </div>
  </div>
  <section style="padding-top:0">
    <div class="wrap detail-grid">
      <div>
        <div class="detail-block">
          <h2>{L['approach_h']}</h2>
          <p>{L['approach_p']}</p>
        </div>
        <div class="detail-block">
          <h2>{L['what_h']}</h2>
          <ul class="bullets">{bullets_html}</ul>
        </div>
      </div>
      <aside class="side-card side-cta">
        <a class="btn btn-primary js-contact" href="#contact" data-subject="{title}">{L['quote']}</a>
      </aside>
    </div>
  </section>""" + _cta_panel(L["d_cta_h"], L["d_cta_p"], L["cta_btn"], rel(frm, "contact.html" if lang == "fr" else "en/contact.html"), title)
    other = "en" if lang == "fr" else "fr"
    here_fr = frm if lang == "fr" else counterpart("en", i, slug)
    here_en = frm if lang == "en" else counterpart("fr", i, slug)
    return g.page(lang, base, title, desc, "expertises", body, ll(frm, here_fr, here_en))

def build_about_fr():
    team = [("FE", "Direction générale", "Pilotage stratégique et développement des activités d'INGENIOS."),
            ("RH", "Pôle Audit, Assistance & Conseils", "Audit organisationnel, RH, juridique et accompagnement des équipes."),
            ("TD", "Pôle Technologie & Healthcare", "Conseil digital, développement de solutions et santé numérique.")]
    team_html = "".join(f"""<div class="team-card"><div class="avatar">{i}</div><h4>{t}</h4><p>{d}</p></div>""" for i, t, d in team)
    body = f"""
  {g.breadcrumb("", [("Accueil", "index.html"), ("À propos", None)])}
  <div class="page-hero">
    <div class="wrap">
      <span class="eyebrow">À propos</span>
      <h1>Une structure d'expertise au service des organisations</h1>
      <p class="lead">INGENIOS accompagne entreprises, institutions et ONG dans l'optimisation de leur fonctionnement et l'augmentation de leur productivité, à la croisée du droit, des ressources humaines, de l'administration et de l'innovation technologique.</p>
    </div>
  </div>
  <section style="padding-top:0">
    <div class="wrap about-grid">
      <div>
        <h2>Notre mission</h2>
        <div class="txt">
          <p>Notre ambition est de simplifier, structurer et faire progresser les organisations, en plaçant l'expertise, l'innovation et l'impact au centre de chacune de nos interventions.</p>
          <p>Nous intervenons aussi bien sur des missions d'audit et de conseil classiques que sur des projets de transformation digitale et de santé numérique, avec la même exigence de rigueur et de résultat.</p>
        </div>
      </div>
      <div class="facts">
        <dl>
          <div class="fact"><dt>Nos domaines</dt><dd>Audit, assistance et conseils, technologie et Healthcare</dd></div>
          <div class="fact"><dt>Notre métier</dt><dd>Expertise Juridique et RH, Innovation Technologique et Santé</dd></div>
          <div class="fact"><dt>Nos interlocuteurs</dt><dd>Entreprises, institutions et ONG</dd></div>
          <div class="fact"><dt>Implantation</dt><dd>Tokoin, Lomé, TOGO</dd></div>
        </dl>
      </div>
    </div>
  </section>
  <section class="surface">
    <div class="wrap">
      <div class="section-head"><h2>Notre organisation</h2><p>Une équipe pluridisciplinaire organisée autour de nos trois domaines d'expertise.</p></div>
      <div class="team-grid">{team_html}</div>
    </div>
  </section>
  <section class="approach">
    <div class="wrap">
      <div class="section-head"><h2>Nos valeurs</h2><p>Ce qui guide chacune de nos interventions, au quotidien.</p></div>
      <div class="approach-grid">
        <div class="step">{g.ICONS['check']}<h3>Rigueur</h3><p>Des méthodes éprouvées et une exigence constante de qualité.</p></div>
        <div class="step">{g.ICONS['heart']}<h3>Intégrité</h3><p>Une relation de confiance fondée sur la transparence et l'éthique professionnelle.</p></div>
        <div class="step">{g.ICONS['users']}<h3>Proximité</h3><p>Un accompagnement humain, au plus près des réalités de chaque structure.</p></div>
        <div class="step">{g.ICONS['data']}<h3>Innovation</h3><p>Une veille constante pour proposer des solutions actuelles et pertinentes.</p></div>
      </div>
    </div>
  </section>
  <section class="cta" id="contact">
    <div class="wrap"><div class="cta-panel"><div><h2>Envie d'en savoir plus ?</h2><p>Échangeons sur votre organisation et vos priorités.</p>
      <a class="btn js-contact" href="contact.html">Parlons de votre projet</a></div></div></div>
  </section>"""
    return g.page("fr", "", "À propos", "INGENIOS : mission, valeurs et organisation.", "apropos", body, ll_root("a-propos.html"))


def build_works_fr():
    cases = [
        ("Audit, Assistance & Conseils", "Audit organisationnel d'un groupe multi-activités", "Diagnostic complet de la gouvernance et des processus RH, avec plan d'action priorisé sur 12 mois."),
        ("Technologie & Transformation Digitale", "Digitalisation des processus RH d'une PME", "Déploiement d'outils numériques pour automatiser le recrutement, l'évaluation et la formation."),
        ("Healthcare", "Accompagnement d'une structure de soins", "Mise en place d'un dossier patient informatisé et sensibilisation des équipes soignantes."),
        ("Audit, Assistance & Conseils", "Recrutement de cadres pour une institution", "Sourcing, évaluation et intégration de profils clés en moins de 8 semaines."),
    ]
    cases_html = "".join(f"""<article class="case-card"><span class="tag">{tag}</span><h3>{title}</h3><p>{desc}</p></article>""" for tag, title, desc in cases)
    body = f"""
  {g.breadcrumb("", [("Accueil", "index.html"), ("Réalisations", None)])}
  <div class="page-hero">
    <div class="wrap">
      <span class="eyebrow">Réalisations</span>
      <h1>Des interventions concrètes, au service de nos clients</h1>
      <p class="lead">Un aperçu représentatif de nos missions récentes, dans nos trois domaines d'expertise.</p>
    </div>
  </div>
  <section style="padding-top:0">
    <div class="wrap">
      <div class="stats-row">
        <div class="stat"><b>12+</b><span>ans d'expérience cumulée</span></div>
        <div class="stat"><b>3</b><span>domaines d'expertise intégrés</span></div>
        <div class="stat"><b>2</b><span>pays d'intervention</span></div>
        <div class="stat"><b>360°</b><span>de l'audit au digital</span></div>
      </div>
    </div>
  </section>
  <section style="padding-top:0">
    <div class="wrap"><div class="case-grid">{cases_html}</div></div>
  </section>
  <section class="cta" id="contact">
    <div class="wrap"><div class="cta-panel"><div><h2>Votre projet pourrait être le prochain</h2><p>Parlons de vos enjeux et de la façon dont nous pouvons vous accompagner.</p>
      <a class="btn js-contact" href="contact.html">Parlons de votre projet</a></div></div></div>
  </section>"""
    return g.page("fr", "", "Réalisations", "Références et missions représentatives d'INGENIOS.", "realisations", body, ll_root("realisations.html"))


def build_news_fr():
    posts = [
        ("12 sept. 2026", "Pourquoi structurer sa fonction RH avant de digitaliser", "Les prérequis organisationnels d'une transformation digitale réussie.", "news-rh-structure.svg", "Organigramme illustrant la structuration de la fonction RH"),
        ("28 août 2026", "Cybersécurité : les fondamentaux pour les PME", "Cinq réflexes simples pour réduire les risques numériques de votre structure.", "news-cybersecurite.svg", "Bouclier et cadenas illustrant la cybersécurité"),
        ("14 juil. 2026", "Santé numérique : ce que change le dossier patient informatisé", "Comment la digitalisation améliore la coordination des soins.", "news-sante-numerique.svg", "Tablette affichant un dossier patient informatisé"),
    ]
    cards = "".join(f"""<article class="news-card"><div class="thumb"><img src="assets/images/{img}" alt="{alt}" loading="lazy"></div><div class="body"><span class="date">{d}</span><h3>{t}</h3><p>{s}</p></div></article>""" for d, t, s, img, alt in posts)
    body = f"""
  {g.breadcrumb("", [("Accueil", "index.html"), ("Actualités", None)])}
  <div class="page-hero">
    <div class="wrap">
      <span class="eyebrow">Actualités</span>
      <h1>Nos analyses et prises de position</h1>
      <p class="lead">Retrouvez nos publications sur l'audit, la transformation digitale et la santé numérique.</p>
    </div>
  </div>
  <section style="padding-top:0"><div class="wrap"><div class="news-grid">{cards}</div></div></section>
  <section style="padding-top:0">
    <div class="wrap">
      <div class="newsletter">
        <div><h3 style="font-size:20px;font-weight:700">Recevez nos publications</h3><p style="margin-top:6px;color:var(--muted)">Une sélection de nos analyses, directement par email.</p></div>
        <div><form id="newsletterForm" novalidate><input type="email" required placeholder="Votre email" aria-label="Votre email"><button class="btn btn-primary" type="submit">S'inscrire</button></form><p class="form-status" id="newsletterStatus"></p></div>
      </div>
    </div>
  </section>"""
    return g.page("fr", "", "Actualités", "Analyses et publications d'INGENIOS.", "actualites", body, ll_root("actualites.html"))


def build_contact_fr():
    body = f"""
  {g.breadcrumb("", [("Accueil", "index.html"), ("Contact", None)])}
  <div class="page-hero">
    <div class="wrap">
      <span class="eyebrow">Contact</span>
      <h1>Parlons de votre projet</h1>
      <p class="lead">Une question, un besoin d'audit, de recrutement ou de transformation digitale ? Notre équipe vous répond rapidement.</p>
    </div>
  </div>
  <section style="padding-top:0">
    <div class="wrap contact-grid">
      <div class="contact-info">
        <div class="item"><div class="ico">{g.ICONS['pin']}</div><div><h4>Adresse</h4><p>Tokoin, Lomé, TOGO</p></div></div>
        <div class="item"><div class="ico">{g.ICONS['phone']}</div><div><h4>Téléphone</h4><p>Togo : <a href="tel:+22898912439">+228 98 91 24 39</a></p><p>Bénin : <a href="tel:+2290147736495">+229 01 47 73 64 95</a> (Appel &amp; WhatsApp)</p></div></div>
        <div class="item"><div class="ico">{g.ICONS['mail']}</div><div><h4>Email</h4><p><a href="mailto:contact@ingenios.com">contact@ingenios.com</a></p></div></div>
        <div class="item"><div class="ico">{g.ICONS['clock']}</div><div><h4>Disponibilité</h4><p>Lundi – Vendredi, 8h – 18h (GMT)</p></div></div>
        <div class="channels">
          <a class="btn btn-outline btn-sm" href="tel:+22898912439">Appeler (Togo)</a>
          <a class="btn btn-outline btn-sm" href="https://wa.me/2290147736495" target="_blank" rel="noopener">WhatsApp</a>
          <a class="btn btn-outline btn-sm" href="mailto:contact@ingenios.com">Envoyer un email</a>
        </div>
        <a class="map-link" href="https://www.google.com/maps/search/?api=1&amp;query=Tokoin%2C%20Lom%C3%A9%2C%20Togo" target="_blank" rel="noopener">{g.ICONS['pin']}<span><strong>Voir sur la carte</strong><br>Tokoin, Lomé, TOGO</span></a>
      </div>
      <div class="form-card">
        <form id="pageContactForm" novalidate>
          <h3 style="font-size:22px;font-weight:700">Envoyez-nous un message</h3>
          <div class="form-row">
            <div class="field" id="pf-nom"><label for="p-nom">Nom complet</label><input type="text" id="p-nom" required autocomplete="name"><span class="err-msg">Merci d'indiquer votre nom.</span></div>
            <div class="field" id="pf-email"><label for="p-email">Email</label><input type="email" id="p-email" required autocomplete="email"><span class="err-msg">Merci d'indiquer un email valide.</span></div>
          </div>
          <div class="form-row">
            <div class="field"><label for="p-tel">Téléphone (optionnel)</label><input type="tel" id="p-tel"></div>
            <div class="field"><label for="p-sujet">Domaine concerné</label>
              <select id="p-sujet">
                <option>Audit, Assistance &amp; Conseils</option>
                <option>Technologie &amp; Transformation Digitale</option>
                <option>Healthcare</option>
                <option>Autre demande</option>
              </select>
            </div>
          </div>
          <div class="field" id="pf-msg"><label for="p-msg">Votre message</label><textarea id="p-msg" rows="5" required></textarea><span class="err-msg">Merci de décrire brièvement votre besoin.</span></div>
          <button type="submit" class="btn btn-primary" id="pageFormSubmit">Envoyer le message</button>
          <p class="form-status" id="pageFormStatus">Champs marqués requis. Réponse sous 48h ouvrées.</p>
        </form>
        <div class="form-success" id="pageFormSuccess" style="display:none">
          <div class="ico-ok"><svg viewBox="0 0 24 24"><path d="m20 6-11 11-5-5"/></svg></div>
          <h3 style="font-size:22px;font-weight:700">Message envoyé</h3>
          <p style="margin-top:8px;color:var(--muted)">Merci, notre équipe revient vers vous très rapidement.</p>
        </div>
      </div>
    </div>
  </section>"""
    return g.page("fr", "", "Contact", "Contactez INGENIOS — Tokoin, Lomé, TOGO.", "contact", body, ll_root("contact.html"))


# ================================================================ PAGES EN (parité complète avec le FR)
def build_about_en():
    team = [("GM", "General Management", "Strategic leadership and business development at INGENIOS."),
            ("HR", "Audit, Assistance & Advisory practice", "Organisational, HR and legal audit, and support for teams."),
            ("TD", "Technology & Healthcare practice", "Digital advisory, solution development and digital health.")]
    team_html = "".join(f"""<div class="team-card"><div class="avatar">{i}</div><h4>{t}</h4><p>{d}</p></div>""" for i, t, d in team)
    L = T["en"]
    facts = "".join(f'<div class="fact"><dt>{dt}</dt><dd>{dd}</dd></div>' for dt, dd in L["facts"])
    body = f"""
  {g.breadcrumb("", [("Home", "index.html"), ("About", None)])}
  <div class="page-hero">
    <div class="wrap">
      <span class="eyebrow">About</span>
      <h1>An advisory firm serving organisations</h1>
      <p class="lead">INGENIOS supports businesses, institutions and NGOs in optimising their operations and increasing their productivity, at the crossroads of law, human resources, administration and technology innovation.</p>
    </div>
  </div>
  <section style="padding-top:0">
    <div class="wrap about-grid">
      <div>
        <h2>Our mission</h2>
        <div class="txt">
          <p>Our ambition is to simplify, structure and grow organisations, placing expertise, innovation and impact at the heart of every engagement.</p>
          <p>We work on classic audit and advisory assignments as well as digital transformation and digital health projects, with the same commitment to rigour and results.</p>
        </div>
      </div>
      <div class="facts">
        <dl>
          {facts}
        </dl>
      </div>
    </div>
  </section>
  <section class="surface">
    <div class="wrap">
      <div class="section-head"><h2>Our organisation</h2><p>A multidisciplinary team organised around our three areas of expertise.</p></div>
      <div class="team-grid">{team_html}</div>
    </div>
  </section>
  <section class="approach">
    <div class="wrap">
      <div class="section-head"><h2>Our values</h2><p>What guides each of our engagements, every day.</p></div>
      <div class="approach-grid">
        <div class="step">{g.ICONS['check']}<h3>Rigour</h3><p>Proven methods and a constant commitment to quality.</p></div>
        <div class="step">{g.ICONS['heart']}<h3>Integrity</h3><p>A relationship of trust built on transparency and professional ethics.</p></div>
        <div class="step">{g.ICONS['users']}<h3>Proximity</h3><p>Human-centred support, close to the realities of each organisation.</p></div>
        <div class="step">{g.ICONS['data']}<h3>Innovation</h3><p>Constant monitoring to offer solutions that are current and relevant.</p></div>
      </div>
    </div>
  </section>
  <section class="cta" id="contact">
    <div class="wrap"><div class="cta-panel"><div><h2>Want to know more?</h2><p>Let's discuss your organisation and your priorities.</p>
      <a class="btn js-contact" href="contact.html">Let's talk about your project</a></div></div></div>
  </section>"""
    return g.page("en", "../", "About", "INGENIOS: mission, values and organisation.", "apropos", body, ll_en("about.html", "a-propos.html"))


def build_works_en():
    cases = [("Audit, Assistance & Advisory", "Organisational audit for a multi-business group", "Full review of governance and HR processes, with a prioritised 12-month action plan."),
             ("Technology & Digital Transformation", "HR process digitisation for an SME", "Deployment of digital tools to automate recruitment, evaluation and training."),
             ("Healthcare", "Support for a healthcare facility", "Rollout of an electronic patient record and awareness training for care teams."),
             ("Audit, Assistance & Advisory", "Recruiting senior managers for an institution", "Sourcing, assessment and onboarding of key profiles in under 8 weeks.")]
    cases_html = "".join(f"""<article class="case-card"><span class="tag">{tag}</span><h3>{title}</h3><p>{desc}</p></article>""" for tag, title, desc in cases)
    body = f"""
  {g.breadcrumb("", [("Home", "index.html"), ("Track record", None)])}
  <div class="page-hero">
    <div class="wrap">
      <span class="eyebrow">Track record</span>
      <h1>Concrete engagements, at the service of our clients</h1>
      <p class="lead">A representative overview of our recent assignments across our three areas of expertise.</p>
    </div>
  </div>
  <section style="padding-top:0">
    <div class="wrap">
      <div class="stats-row">
        <div class="stat"><b>12+</b><span>years of combined experience</span></div>
        <div class="stat"><b>3</b><span>integrated areas of expertise</span></div>
        <div class="stat"><b>2</b><span>countries of operation</span></div>
        <div class="stat"><b>360°</b><span>from audit to digital</span></div>
      </div>
    </div>
  </section>
  <section style="padding-top:0">
    <div class="wrap"><div class="case-grid">{cases_html}</div></div>
  </section>
  <section class="cta" id="contact">
    <div class="wrap"><div class="cta-panel"><div><h2>Your project could be next</h2><p>Let's discuss your challenges and how we can support you.</p>
      <a class="btn js-contact" href="contact.html">Let's talk about your project</a></div></div></div>
  </section>"""
    return g.page("en", "../", "Track record", "INGENIOS references and representative engagements.", "realisations", body, ll_en("works.html", "realisations.html"))


def build_news_en():
    posts = [("Sep 12, 2026", "Why structure HR before you digitise", "The organisational prerequisites for a successful digital transformation.", "news-rh-structure.svg", "Organisation chart illustrating HR structuring"),
             ("Aug 28, 2026", "Cybersecurity basics for SMEs", "Five simple steps to reduce your organisation's digital risk.", "news-cybersecurite.svg", "Shield and padlock illustrating cybersecurity"),
             ("Jul 14, 2026", "Digital health: what the electronic patient record changes", "How digitalisation improves the coordination of care.", "news-sante-numerique.svg", "Tablet showing an electronic patient record")]
    cards = "".join(f"""<article class="news-card"><div class="thumb"><img src="../assets/images/{img}" alt="{alt}" loading="lazy"></div><div class="body"><span class="date">{d}</span><h3>{t}</h3><p>{s}</p></div></article>""" for d, t, s, img, alt in posts)
    body = f"""
  {g.breadcrumb("", [("Home", "index.html"), ("Insights", None)])}
  <div class="page-hero">
    <div class="wrap">
      <span class="eyebrow">Insights</span>
      <h1>Our analyses and perspectives</h1>
      <p class="lead">Read our publications on audit, digital transformation and digital health.</p>
    </div>
  </div>
  <section style="padding-top:0"><div class="wrap"><div class="news-grid">{cards}</div></div></section>
  <section style="padding-top:0">
    <div class="wrap">
      <div class="newsletter">
        <div><h3 style="font-size:20px;font-weight:700">Receive our publications</h3><p style="margin-top:6px;color:var(--muted)">A selection of our analyses, delivered straight to your inbox.</p></div>
        <div><form id="newsletterForm" novalidate><input type="email" required placeholder="Your email" aria-label="Your email"><button class="btn btn-primary" type="submit">Subscribe</button></form><p class="form-status" id="newsletterStatus"></p></div>
      </div>
    </div>
  </section>"""
    return g.page("en", "../", "Insights", "INGENIOS analyses and publications.", "actualites", body, ll_en("insights.html", "actualites.html"))


def build_contact_en():
    body = f"""
  {g.breadcrumb("", [("Home", "index.html"), ("Contact", None)])}
  <div class="page-hero">
    <div class="wrap">
      <span class="eyebrow">Contact</span>
      <h1>Let's talk about your project</h1>
      <p class="lead">A question, or a need for audit, recruitment or digital transformation? Our team responds quickly.</p>
    </div>
  </div>
  <section style="padding-top:0">
    <div class="wrap contact-grid">
      <div class="contact-info">
        <div class="item"><div class="ico">{g.ICONS['pin']}</div><div><h4>Address</h4><p>Tokoin, Lomé, TOGO</p></div></div>
        <div class="item"><div class="ico">{g.ICONS['phone']}</div><div><h4>Phone</h4><p>Togo: <a href="tel:+22898912439">+228 98 91 24 39</a></p><p>Benin: <a href="tel:+2290147736495">+229 01 47 73 64 95</a> (Call &amp; WhatsApp)</p></div></div>
        <div class="item"><div class="ico">{g.ICONS['mail']}</div><div><h4>Email</h4><p><a href="mailto:contact@ingenios.com">contact@ingenios.com</a></p></div></div>
        <div class="item"><div class="ico">{g.ICONS['clock']}</div><div><h4>Availability</h4><p>Monday – Friday, 8am – 6pm (GMT)</p></div></div>
        <div class="channels">
          <a class="btn btn-outline btn-sm" href="tel:+22898912439">Call (Togo)</a>
          <a class="btn btn-outline btn-sm" href="https://wa.me/2290147736495" target="_blank" rel="noopener">WhatsApp</a>
          <a class="btn btn-outline btn-sm" href="mailto:contact@ingenios.com">Send an email</a>
        </div>
        <a class="map-link" href="https://www.google.com/maps/search/?api=1&amp;query=Tokoin%2C%20Lom%C3%A9%2C%20Togo" target="_blank" rel="noopener">{g.ICONS['pin']}<span><strong>View on the map</strong><br>Tokoin, Lomé, TOGO</span></a>
      </div>
      <div class="form-card">
        <form id="pageContactForm" novalidate>
          <h3 style="font-size:22px;font-weight:700">Send us a message</h3>
          <div class="form-row">
            <div class="field" id="pf-nom"><label for="p-nom">Full name</label><input type="text" id="p-nom" required autocomplete="name"><span class="err-msg">Please enter your name.</span></div>
            <div class="field" id="pf-email"><label for="p-email">Email</label><input type="email" id="p-email" required autocomplete="email"><span class="err-msg">Please enter a valid email.</span></div>
          </div>
          <div class="form-row">
            <div class="field"><label for="p-tel">Phone (optional)</label><input type="tel" id="p-tel"></div>
            <div class="field"><label for="p-sujet">Area of interest</label>
              <select id="p-sujet">
                <option>Audit, Assistance &amp; Advisory</option>
                <option>Technology &amp; Digital Transformation</option>
                <option>Healthcare</option>
                <option>Other enquiry</option>
              </select>
            </div>
          </div>
          <div class="field" id="pf-msg"><label for="p-msg">Your message</label><textarea id="p-msg" rows="5" required></textarea><span class="err-msg">Please briefly describe your needs.</span></div>
          <button type="submit" class="btn btn-primary" id="pageFormSubmit">Send message</button>
          <p class="form-status" id="pageFormStatus">All fields marked are required. We reply within 48 business hours.</p>
        </form>
        <div class="form-success" id="pageFormSuccess" style="display:none">
          <div class="ico-ok"><svg viewBox="0 0 24 24"><path d="m20 6-11 11-5-5"/></svg></div>
          <h3 style="font-size:22px;font-weight:700">Message sent</h3>
          <p style="margin-top:8px;color:var(--muted)">Thank you, our team will be in touch very shortly.</p>
        </div>
      </div>
    </div>
  </section>"""
    return g.page("en", "../", "Contact", "Contact INGENIOS — Tokoin, Lomé, TOGO.", "contact", body, ll_en("contact.html", "contact.html"))


# ================================================================ BUILD
def run():
    # Pages racine FR
    g.write("index.html", build_home("fr"))
    g.write("a-propos.html", build_about_fr())
    g.write("realisations.html", build_works_fr())
    g.write("actualites.html", build_news_fr())
    g.write("contact.html", build_contact_fr())
    # Pages racine EN
    g.write("en/index.html", build_home("en"))
    g.write("en/about.html", build_about_en())
    g.write("en/works.html", build_works_en())
    g.write("en/insights.html", build_news_en())
    g.write("en/contact.html", build_contact_en())

    for lang in ("fr", "en"):
        for i, P in enumerate(ENTRIES[lang]):
            g.write(P["hub"], build_hub(lang, i))
            if P["has_audit"]:
                g.write(page_path(lang, i, "audit"), build_audit(lang, i))
                for ct in P["cats"]:
                    g.write(page_path(lang, i, ct["slug"]), build_detail(lang, i, ct, True))
            for it in P["items"]:
                if it["slug"] == "audit":
                    continue
                g.write(page_path(lang, i, it["slug"]), build_detail(lang, i, it, False))
    print("Site généré avec succès.")

if __name__ == "__main__":
    run()
