"""Generates the HTML pages. Edit content here, then run: python3 build.py"""
from pathlib import Path

EMAIL = "info@abdxr.com"
SITE = "https://abdxr.com"
NAV = [("about", "About"), ("services", "Services"), ("projects", "Projects"), ("contact", "Contact")]

def rows(items):
    return '<div class="rows">' + "".join(f"<div class='row'><h3>{t}</h3><p>{d}</p></div>" for t, d in items) + "</div>"

def section(title, body):
    return f'<section class="wrap split"><h2>{title}</h2><div>{body}</div></section>'

def intro(title, lead, extra=""):
    return f'<header class="wrap intro"><h1>{title}</h1><p class="lead">{lead}</p>{extra}</header>'

SERVICES = [
    ("Web development", "Fast, responsive websites built on clean code, from a single page to a multi-page site."),
    ("Digital projects", "Focused builds that take an idea from a written brief to a working first version."),
    ("Online solutions", "Practical tools for the web, such as forms and small utilities that remove repeated work."),
]
STEPS = [
    ("1. Understand", "We agree on the goal, the audience and what is out of scope."),
    ("2. Design", "Structure and layout come first, then visual detail."),
    ("3. Build", "You review working pages as they take shape."),
    ("4. Hand over", "You receive the source files and notes on how to maintain them."),
]
CTA = section("Start a conversation", f'<p>Describe what you want to build and where you are with it.</p><p><a class="button" href="contact.html">Contact ABDXR</a></p>')

FORM = f'''<form id="contact-form" novalidate>
<label for="name">Name</label><input id="name" name="name" autocomplete="name" required minlength="2" maxlength="80">
<small id="name-error"></small>
<label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" required maxlength="120">
<small id="email-error"></small>
<label for="message">Message</label><textarea id="message" name="message" rows="6" required minlength="20" maxlength="1500"></textarea>
<small id="message-error"></small>
<button class="button">Open email draft</button>
<p id="status" role="status"></p>
<noscript><p>The form needs JavaScript. Email {EMAIL} instead.</p></noscript>
</form>'''

def legal(parts):
    body = "".join(f"<h2>{t}</h2><p>{d}</p>" for t, d in parts)
    return f'<div class="wrap legal"><p>Last updated: 24 December 2026</p>{body}</div>'

PAGES = {
 "index": ("Independent digital practice", "An independent digital practice exploring thoughtful websites, useful tools and distinctive online experiences.",
   '<header class="wrap intro hero"><h1>Independent thinking.<br>Digital made tangible.</h1><p class="lead">An independent digital practice exploring thoughtful websites, useful tools and distinctive online experiences.</p><p class="actions"><a class="button" href="contact.html">Start a project</a><a href="services.html">View services</a></p></header>'
   + section("What we do", rows(SERVICES)) + section("How work runs", rows(STEPS)) + CTA),
 "about": ("About", "About ABDXR, an independent digital practice.",
   intro("Independent by design.", "ABDXR is an independent digital practice focused on making useful, considered things for the web.")
   + section("Principles", rows([("Clarity", "Plain language and obvious navigation."), ("Performance", "Light pages that load quickly on phones."), ("Maintainability", "Organised code that is easy to change later."), ("Honesty", "Clear scope, and no claims we cannot support.")])) + CTA),
 "services": ("Services", "A focused independent practice for considered digital experiences.",
   intro("Services", "A focused practice for building considered digital experiences.") + section("Areas", rows(SERVICES)) + section("Process", rows(STEPS)) + CTA),
 "projects": ("Projects", "A look at digital work being developed by ABDXR.",
   intro("Projects", "Selected work is being prepared. New projects will appear here when they are ready to share.") + section("In progress", '<p>ABDXR is currently building its first collection of independent digital projects. This space will feature selected work, with context on the idea, process and outcome, once each project is ready to publish.</p>') + CTA),
 "contact": ("Contact", "Contact ABDXR by email.",
   intro("Contact", "Tell us about your project.") + section("Send a message", FORM) + section("Email", f'<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>')),
 "privacy": ("Privacy Policy", "How ABDXR handles information.",
   intro("Privacy Policy", "What happens to information when you use abdxr.com.") + legal([
   ("What we collect", "The contact form does not send or store data on this website. It prepares a draft in your own email app. If you send it, we receive your email address, name and message."),
   ("How we use it", "We use it to reply to you and to manage any work you ask about. We do not sell it."),
   ("Cookies and analytics", "The site code sets no cookies and includes no analytics or advertising trackers."),
   ("Third parties", "Fonts load from Google Fonts, so Google receives technical data such as your IP address. The hosting and email providers may also process technical data."),
   ("Retention and your rights", f"We keep correspondence only as long as needed. To ask for access, correction or deletion, email {EMAIL}."),
   ("Changes", "Updates appear on this page with a new date.")])),
 "terms": ("Terms and Conditions", "Terms for using abdxr.com.",
   intro("Terms and Conditions", "The terms for using abdxr.com.") + legal([
   ("Use of the site", "Use the site lawfully and do not attempt to disrupt or gain unauthorised access to it."),
   ("Services", "Content here is general information, not an offer. Scope, price and delivery for any work are agreed separately in writing."),
   ("Ownership", "The ABDXR name and site content belong to ABDXR unless stated otherwise."),
   ("Liability", "The site is provided as is. To the extent the law allows, ABDXR is not liable for losses from relying on it."),
   ("Governing law", "[Placeholder: add the governing country or region.]"),
   ("Contact", f"Questions go to {EMAIL}.")])),
}

def page(slug, title, desc, body):
    nav = "".join(f'<a href="{s}.html"{" aria-current=\"page\"" if s == slug else ""}>{n}</a>' for s, n in NAV)
    url = f"{SITE}/" + ("" if slug == "index" else f"{slug}.html")
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#f5f4ef">
<title>{title} | ABDXR</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title} | ABDXR">
<meta property="og:description" content="{desc}">
<link rel="icon" href="assets/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="assets/styles.css">
<script src="assets/main.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="wrap bar"><a class="logo" href="index.html">ABDXR</a><nav aria-label="Main">{nav}</nav></div>
<main id="main">{body}</main>
<footer><div class="wrap">
<div class="foot"><a href="mailto:{EMAIL}">{EMAIL}</a><a href="privacy.html">Privacy Policy</a><a href="terms.html">Terms and Conditions</a><span>© 2026 ABDXR</span></div>
<p class="mark" aria-hidden="true">ABDXR</p>
</div></footer>
</body>
</html>
'''

for slug, data in PAGES.items():
    Path(f"{slug}.html").write_text(page(slug, *data), encoding="utf-8")
