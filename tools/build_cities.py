"""Build city landing pages from the HOA page shell.

Usage: python3 -I build_cities.py <site_dir> <cities.py dir>
"""
import html
import json
import re
import sys

site, data_dir = sys.argv[1], sys.argv[2]
sys.path.insert(0, data_dir)
from cities import CITIES  # noqa: E402

BY_SLUG = {c["slug"]: c for c in CITIES}
shell = open(f"{site}/hoa-access-control.html").read()
P = 'style="color: var(--gray-600); line-height: 1.7; margin-bottom: 1.5rem;"'
H2 = 'style="color: var(--primary); margin: 2rem 0 1rem;"'
LINK = 'style="color: var(--primary);"'


def e(t):
    return html.escape(t, quote=True)


def page_slug(c):
    return f"security-cameras-{c['slug']}"


def head(c):
    n, county = c["name"], c["county"]
    url = f"https://ssmcctv.com/{page_slug(c)}"
    title = f"Security Cameras in {n}, FL | Security Systems & More"
    desc = (f"Security camera installation, 24/7 system health monitoring and access control in "
            f"{n}, {county}. Free on-site survey from Security Systems & More. Call (561) 693-2624.")
    og_desc = f"Security cameras, 24/7 health monitoring and access control for {n} homes and businesses."
    return (title, desc, og_desc, url)


def schema(c, url):
    n = c["name"]
    service = {
        "@context": "https://schema.org",
        "@type": "Service",
        "serviceType": "Security Camera Installation and Monitoring",
        "name": f"Security Cameras in {n}, FL",
        "url": url,
        "provider": {"@type": "LocalBusiness", "@id": "https://ssmcctv.com/#business",
                     "name": "Security Systems & More", "telephone": "+1-561-693-2624"},
        "areaServed": {"@type": "City", "name": f"{n}, FL",
                       "containedInPlace": {"@type": "AdministrativeArea", "name": f"{c['county']}, FL"}},
    }
    crumbs = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://ssmcctv.com/"},
            {"@type": "ListItem", "position": 2, "name": "Service Areas", "item": "https://ssmcctv.com/service-areas"},
            {"@type": "ListItem", "position": 3, "name": n, "item": url},
        ],
    }
    faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in all_faq(c)],
    }
    return "".join(
        f'<script type="application/ld+json">\n{json.dumps(x, indent=2, ensure_ascii=False)}\n</script>\n'
        for x in (service, crumbs, faq))


def all_faq(c):
    n = c["name"]
    return c["faq"] + [
        (f"Is there a charge for a security survey in {n}?",
         f"No. Our on-site security survey in {n} is free and there is no obligation."),
        ("Do you monitor systems 24/7?",
         "Yes. Our monitoring watches the health of your system around the clock and alerts us when a camera goes offline, video is lost, a hard drive fails or the recorder drops off the network."),
    ]


def main_html(c):
    n, county = c["name"], c["county"]
    props = "\n".join(
        f"        <li><strong>{e(t)}</strong> — {e(d)}</li>" for t, d in c["properties"])
    faqs = "\n".join(
        f'      <h3 style="color: var(--primary); font-size: 1.1rem; margin: 1.5rem 0 0.5rem;">{e(q)}</h3>\n'
        f'      <p style="color: var(--gray-600); line-height: 1.7;">{e(a)}</p>' for q, a in all_faq(c))
    nearby = " · ".join(
        f'<a href="/{page_slug(BY_SLUG[s])}" {LINK}>{e(BY_SLUG[s]["name"])}</a>' for s in c["nearby"])
    return f'''  <main id="page">

  <div style="background: var(--gray-100); padding: 0.75rem 0; font-size: 0.85rem;">
    <div class="container">
      <a href="/" style="color: var(--primary); text-decoration: none;">Home</a> ›
      <a href="/service-areas" style="color: var(--primary); text-decoration: none;">Service Areas</a> ›
      <span style="color: var(--gray-600);">{e(n)}</span>
    </div>
  </div>

  <section class="page-hero">
    <div class="container">
      <h1 class="page-hero-heading">Security Cameras in {e(n)}, FL</h1>
      <p class="page-hero-sub">Installation, 24/7 system health monitoring and access control for {e(n)} homes and businesses</p>
    </div>
  </section>

  <section class="content-section">
    <div class="container" style="max-width: 800px;">
      <p style="margin-bottom: 1.5rem; color: var(--gray-600); font-size: 1.1rem; line-height: 1.7;">
        {e(c["intro"])}
      </p>

      <h2 {H2}>{e(n)} Properties We Protect</h2>
      <ul style="color: var(--gray-600); line-height: 1.8; margin-bottom: 1.5rem;">
{props}
      </ul>

      <h2 {H2}>What We Do in {e(n)}</h2>
      <ul style="color: var(--gray-600); line-height: 1.8; margin-bottom: 1.5rem;">
        <li><strong><a href="/security-camera-installation" {LINK}>Security camera installation</a></strong> — IP and HD cameras, including dome, bullet, turret, PTZ and license plate (LPR) cameras, up to 4K.</li>
        <li><strong><a href="/cctv-monitoring" {LINK}>24/7 system health monitoring</a></strong> — We are alerted when a camera goes offline, video is lost or a hard drive fails, and we contact you.</li>
        <li><strong><a href="/access-control-systems" {LINK}>Access control</a></strong> — Keycard, keyfob, keypad, mobile and biometric entry for doors and gates.</li>
        <li><strong>Service on existing systems</strong> — Repairs, upgrades and monitoring for systems another company installed.</li>
      </ul>

      <h2 {H2}>Why {e(n)} Clients Call Us</h2>
      <p {P}>
        {e(c["local"])}
      </p>
      <p {P}>
        We are a local, independent, family-run company based in West Palm Beach, backed by 25+ years of experience. We serve {e(county)} along with the rest of our service area: Broward, Palm Beach, Martin and St. Lucie counties.
      </p>

      <h2 {H2}>{e(n)} Security Camera FAQ</h2>
{faqs}

      <div style="text-align: center; margin: 3rem 0; padding: 2rem; background: var(--gray-100); border-radius: 12px;">
        <h2 style="color: var(--primary); margin-bottom: 1rem;">Book a Free Security Survey in {e(n)}</h2>
        <p style="color: var(--gray-600); margin-bottom: 1.5rem; font-size: 1.05rem;">
          We'll visit your property, check what you have and show you where your coverage stands.
        </p>
        <a href="/contact" class="btn btn-primary btn-lg">Request a Free Survey</a>
        <a href="tel:+15616932624" class="btn btn-outline btn-lg" style="margin-left: 1rem;">Call (561) 693-2624</a>
      </div>

      <p style="color: var(--gray-600); font-size: 0.95rem;">
        Nearby: {nearby} · <a href="/service-areas" {LINK}>All service areas</a>
      </p>
    </div>
  </section>

  </main>'''


def build(c):
    s = shell
    title, desc, og_desc, url = head(c)
    t, d, o = e(title), e(desc), e(og_desc)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{d}">', s, 1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{t}">', s, 1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{o}">', s, 1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', s, 1)
    s = re.sub(r'<title>[^<]*</title>', f'<title>{t}</title>', s, 1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', s, 1)
    s = re.sub(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{t}">', s, 1)
    s = re.sub(r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{o}">', s, 1)
    # Keep the first JSON-LD block (business details); replace the HOA-specific ones.
    blocks = list(re.finditer(r'<script type="application/ld\+json">.*?</script>\n?', s, re.S))
    s = s[:blocks[1].start()] + schema(c, url) + s[blocks[-1].end():]
    a = s.index('  <main id="page">')
    b = s.index('</main>', a) + len('</main>')
    s = s[:a] + main_html(c) + s[b:]
    out = f"{site}/{page_slug(c)}.html"
    open(out, "w").write(s)
    return page_slug(c)


for c in CITIES:
    print(build(c))
