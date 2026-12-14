"""Build static Betterflow insight pages from the live template.

Usage: python3 build.py <site_dir> <slug> [<slug> ...]
Writes insights/<slug>.html, adds listing card, sitemap, llms.txt, redirect.
"""
import json, re, sys, html as H
sys.path.insert(0, '/home/claude/bf-tools')
from articles import ARTICLES

SITE = sys.argv[1]
TEMPLATE = f'{SITE}/insights/white-label-forex-broker-launch-plan.html'
BASE = 'https://betterflow.club'
ARROW = '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-arrow-up-right" aria-hidden="true"><path d="M7 7h10v10"></path><path d="M7 17 17 7"></path></svg>'
ARROW18 = ARROW.replace('width="24" height="24"', 'width="18" height="18"')
BACK = '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-arrow-left" aria-hidden="true"><path d="m12 19-7-7 7-7"></path><path d="M19 12H5"></path></svg>'

EXTRA_CSS = """<style>
.article-figure{margin:2.5rem 0;background:#f4f2ec;border:1px solid var(--line);border-radius:1.25rem;padding:1.5rem}
.article-figure svg{display:block;width:100%;height:auto}
.article-figure figcaption{color:#4f4f57;font-size:.92rem;line-height:1.5;margin-top:.9rem}
.seo-body p strong{color:var(--ink)}
</style>"""

COOKIE = """<div class="cookie-banner" role="dialog" aria-label="Cookie consent" hidden><p>We use analytics cookies to understand which pages help visitors. No advertising cookies. <a href="/privacy">Privacy policy</a></p><div><button type="button" data-c="denied">Decline</button><button type="button" data-c="granted">Accept</button></div></div>
<script>(function(){var b=document.querySelector('.cookie-banner');try{if(!localStorage.getItem('bf_consent'))b.hidden=false}catch(e){}b.addEventListener('click',function(e){var v=e.target&&e.target.getAttribute('data-c');if(!v)return;try{localStorage.setItem('bf_consent',v)}catch(x){}if(window.gtag)gtag('consent','update',{analytics_storage:v});b.hidden=true;});})();</script>"""


def esc(s):
    return H.escape(s, quote=True)


def strip_next(doc):
    """Remove Next.js runtime + flight data; keep GTM, consent and JSON-LD."""
    def keep(m):
        tag = m.group(0)
        if 'googletagmanager' in tag or 'dataLayer' in tag or 'application/ld+json' in tag:
            return tag
        return ''
    doc = re.sub(r'<script\b[^>]*>.*?</script>', keep, doc, flags=re.S)
    doc = re.sub(r'<link rel="preload" as="script"[^>]*/>', '', doc)
    return doc


def template_parts():
    t = strip_next(open(TEMPLATE, encoding='utf-8').read())
    head = t[:t.index('</head>')]
    gtm = re.search(r'<script async="" src="https://www.googletagmanager.com[^>]*></script>', head).group(0)
    consent = re.search(r'<script>window\.dataLayer.*?</script>', head, re.S).group(0)
    org = re.search(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"ProfessionalService".*?</script>', t, re.S).group(0)
    css = re.search(r'<link rel="stylesheet"[^>]*/>', head).group(0)
    icons = ''.join(re.findall(r'<link rel="(?:shortcut icon|icon|apple-touch-icon)"[^>]*/>', head))
    body = t[t.index('<body'):]
    header = body[body.index('<header'):body.index('</header>') + 9]
    footer = body[body.index('<footer'):body.index('</footer>') + 9]
    return dict(gtm=gtm, consent=consent, org=org, css=css, icons=icons, header=header, footer=footer)


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>'


def render(a, P):
    url = f"{BASE}/insights/{a['slug']}"
    title = a['seo_title']
    desc = a['description']
    person = {"@type": "Person", "@id": f"{BASE}/jane-bodrichenko#person", "name": "Jane Bodrichenko",
              "url": f"{BASE}/jane-bodrichenko", "sameAs": ["https://www.linkedin.com/in/jane-bodrichenko-58862a130"]}
    article_ld = {"@context": "https://schema.org", "@type": "Article", "headline": a['h1'], "description": desc,
                  "datePublished": a['date'], "dateModified": a['date'], "author": person,
                  "image": f"{BASE}/og-image.png", "keywords": ', '.join(a['keywords']),
                  "articleSection": "Insights", "inLanguage": "en",
                  "publisher": {"@type": "Organization", "@id": f"{BASE}/#organization", "name": "Betterflow", "url": BASE,
                                "logo": {"@type": "ImageObject", "url": f"{BASE}/icon-512.png"}},
                  "mainEntityOfPage": url}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE},
        {"@type": "ListItem", "position": 2, "name": "Insights", "item": f"{BASE}/insights"},
        {"@type": "ListItem", "position": 3, "name": a['h1'], "item": url}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in a['faq']]}

    head = (
        '<!DOCTYPE html><html lang="en" class="scroll-smooth"><head><meta charSet="utf-8"/>'
        '<meta name="viewport" content="width=device-width, initial-scale=1"/>'
        + P['css'] + P['gtm'] +
        f'<title>{esc(title)}</title>'
        f'<meta name="description" content="{esc(desc)}"/>'
        '<link rel="author" href="https://www.linkedin.com/in/jane-bodrichenko-58862a130"/>'
        '<meta name="author" content="Jane Bodrichenko"/>'
        f'<meta name="keywords" content="{esc(",".join(a["keywords"]))}"/>'
        '<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1"/>'
        f'<link rel="canonical" href="{url}"/>'
        f'<meta property="og:title" content="{esc(title)}"/>'
        f'<meta property="og:description" content="{esc(desc)}"/>'
        f'<meta property="og:url" content="{url}"/>'
        '<meta property="og:site_name" content="Betterflow"/><meta property="og:locale" content="en_GB"/>'
        f'<meta property="og:image" content="{BASE}/og-image.png"/><meta property="og:image:width" content="1200"/>'
        '<meta property="og:image:height" content="630"/>'
        '<meta property="og:image:alt" content="Betterflow — process optimisation, AI automation and development"/>'
        '<meta property="og:type" content="article"/>'
        f'<meta property="article:published_time" content="{a["date"]}"/>'
        f'<meta property="article:modified_time" content="{a["date"]}"/>'
        '<meta property="article:author" content="Jane Bodrichenko"/>'
        '<meta name="twitter:card" content="summary_large_image"/>'
        f'<meta name="twitter:title" content="{esc(title)}"/>'
        f'<meta name="twitter:description" content="{esc(desc)}"/>'
        f'<meta name="twitter:image" content="{BASE}/og-image.png"/>'
        + P['icons'] + P['consent'] + EXTRA_CSS + '</head>'
    )

    parts = ['<body class="antialiased"><main>', P['org'], ld(article_ld), ld(crumbs), ld(faq), P['header']]
    parts.append(
        f'<article class="article-hero"><a href="/insights">{BACK} All insights</a><div>'
        f'<span class="eyebrow">{esc(a["eyebrow"])}</span><h1>{esc(a["h1"])}</h1><p>{esc(a["lede"])}</p>'
        f'<div class="article-meta"><span>By Jane Bodrichenko</span><span>{a["date_h"]}</span><span>{a["read"]} min read</span></div></div></article>')
    parts.append(
        f'<section class="article-top"><div class="short-answer"><strong>Short answer:</strong> {a["short"]}</div>'
        f'<p class="last-updated"><em>Last updated: {a["date_h"]}</em></p><div class="takeaways"><h2>Key takeaways</h2><ul>'
        + ''.join(f'<li>{t}</li>' for t in a['takeaways']) + '</ul></div></section>')
    body = ['<section class="seo-body">']
    for i, s in enumerate(a['sections'], 1):
        body.append(f'<article><div class="seo-body-index">{i:02d}</div><div><h2>{esc(s["h"])}</h2>{s["html"]}</div></article>')
    body.append('</section>')
    parts.append(''.join(body))
    if a.get('steps'):
        parts.append(f'<section class="article-block"><h2>{esc(a["steps"][0])}</h2><ol class="article-steps">'
                     + ''.join(f'<li><strong>{esc(t)}.</strong> {d}</li>' for t, d in a['steps'][1]) + '</ol></section>')
    parts.append('<section class="article-block"><h2>Red flags</h2><ul class="article-flags">'
                 + ''.join(f'<li>{f}</li>' for f in a['flags']) + '</ul></section>')
    parts.append(f'<section class="article-block"><div class="article-cta"><h2>{esc(a["cta_h"])}</h2><p>{a["cta_p"]}</p>'
                 f'<a href="/contact">Discuss your project {ARROW}</a></div></section>')
    parts.append(
        '<section class="author-box "><span>ABOUT THE AUTHOR</span><h2>Jane Bodrichenko</h2><p>PMP-certified project and delivery manager with 11+ years in fintech, forex brokerage, prop trading and iGaming. She maps operations, runs launches and migrations, and works as a fractional COO for growing teams.</p>'
        f'<a href="/jane-bodrichenko">More about Jane {ARROW}</a> <a href="https://www.linkedin.com/in/jane-bodrichenko-58862a130" target="_blank" rel="noreferrer">LinkedIn {ARROW}</a></section>')
    parts.append('<section class="faq"><span class="eyebrow">FREQUENTLY ASKED QUESTIONS</span><h2>Useful questions,<br/><em>clear answers.</em></h2><div>'
                 + ''.join(f'<details><summary><span>{i:02d}</span>{esc(q)}<b>+</b></summary><p>{esc(ans)}</p></details>' for i, (q, ans) in enumerate(a['faq'], 1))
                 + '</div></section>')
    parts.append('<section class="related-links"><span class="eyebrow">RELATED SERVICES AND GUIDES</span><div>'
                 + ''.join(f'<a href="{h}"><span>{k}</span><strong>{esc(t)}</strong>{ARROW18}</a>' for k, t, h in a['related'])
                 + '</div></section>')
    parts.append(f'<section class="seo-cta"><span class="eyebrow">START WITH THE REAL WORKFLOW</span><h2>{a["final_h"]}</h2>'
                 f'<p>{esc(a["final_p"])}</p><a href="/contact">Discuss your project {ARROW}</a></section>')
    parts.append(P['footer'] + '</main>' + COOKIE + '</body></html>')
    return head + ''.join(parts)


def add_listing(a):
    p = f'{SITE}/insights.html'
    doc = open(p, encoding='utf-8').read()
    if f'href="/insights/{a["slug"]}"' in doc:
        return
    doc = strip_next(doc)
    if 'class="cookie-banner"' not in doc:
        doc = doc.replace('</body>', COOKIE + '</body>')
    card = (f'<a href="/insights/{a["slug"]}"><div><span>01</span><span>{a["read"]} min read</span></div>'
            f'<h2>{esc(a["h1"])}</h2><p><b>By Jane Bodrichenko</b><br/>{esc(a["card"])}</p>{ARROW}</a>')
    doc = doc.replace('<section class="article-list">', '<section class="article-list">' + card, 1)
    # renumber cards
    start = doc.index('<section class="article-list">'); end = doc.index('</section>', start)
    seg = doc[start:end]; n = [0]
    def num(m):
        n[0] += 1
        return f'<div><span>{n[0]:02d}</span>'
    seg = re.sub(r'<div><span>(?:\d+|0<!-- -->\d)</span>', num, seg)
    doc = doc[:start] + seg + doc[end:]
    open(p, 'w', encoding='utf-8').write(doc)
    # Drop the listing's stale RSC payloads so client-side navigation
    # falls back to loading the static insights.html.
    import glob, os
    for f in [f'{SITE}/insights.txt'] + glob.glob(f'{SITE}/insights/__next.*.txt'):
        if os.path.exists(f):
            os.remove(f)


def add_sitemap(a):
    p = f'{SITE}/sitemap.xml'
    s = open(p, encoding='utf-8').read()
    loc = f'{BASE}/insights/{a["slug"]}'
    if loc in s:
        return
    entry = f'<url>\n<loc>{loc}</loc>\n<lastmod>{a["date"]}T00:00:00.000Z</lastmod>\n<changefreq>monthly</changefreq>\n<priority>0.75</priority>\n</url>\n'
    s = re.sub(r'(<url>\n<loc>https://betterflow.club/insights</loc>\n<lastmod>)[^<]*', rf'\g<1>{a["date"]}T00:00:00.000Z', s)
    s = s.replace('</urlset>', entry + '</urlset>')
    open(p, 'w', encoding='utf-8').write(s)


def add_llms(a):
    p = f'{SITE}/llms.txt'
    s = open(p, encoding='utf-8').read()
    loc = f'{BASE}/insights/{a["slug"]}'
    if loc in s:
        return
    line = f'- [{a["h1"]}]({loc}): {a["description"]}\n'
    s = s.replace('## Guides\n', '## Guides\n' + line, 1)
    open(p, 'w', encoding='utf-8').write(s)


def add_redirect(a):
    p = f'{SITE}/_redirects'
    s = open(p, encoding='utf-8').read()
    rule = f'/insights/{a["slug"]}.html  /insights/{a["slug"]}  301!\n'
    if rule not in s:
        s = s.replace('/insights.html  /insights  301!\n', rule + '/insights.html  /insights  301!\n', 1)
        open(p, 'w', encoding='utf-8').write(s)


if __name__ == '__main__':
    P = template_parts()
    for slug in sys.argv[2:]:
        a = ARTICLES[slug]
        open(f'{SITE}/insights/{slug}.html', 'w', encoding='utf-8').write(render(a, P))
        add_listing(a); add_sitemap(a); add_llms(a); add_redirect(a)
        print('built', slug)
