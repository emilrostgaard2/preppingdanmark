import json, os, html, hashlib, re
ROD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOM = "https://preppingdanmark.dk"
DATA = json.load(open(os.path.join(ROD, "data/produkter.json"), encoding="utf-8"))
VARER = DATA["varer"]
BUTIK = json.load(open(os.path.join(ROD, "data/butikker.json"), encoding="utf-8"))
MDR = "januar februar marts april maj juni juli august september oktober november december".split()
def dato(iso):
    a, m, d = iso.split("-"); return f"{int(d)}. {MDR[int(m)-1]} {a}"
UDGIVET = "2026-12-16"; OPDATERET = "2026-12-16"
def ver(sti):
    return hashlib.md5(open(os.path.join(ROD, sti), "rb").read()).hexdigest()[:8]
e = html.escape
def kr(x):
    return f"{round(x):,}".replace(",", ".") + "\u00a0kr."

IK = {
"vand":'<path d="M12 3c4 5 6 7.6 6 11a6 6 0 0 1-12 0c0-3.4 2-6 6-11z"/><path d="M9 14.5a3 3 0 0 0 3 3"/>',
"mad":'<rect x="6" y="4" width="12" height="17" rx="1.5"/><path d="M6 8h12M6 17h12M10 12.5h4"/>',
"radio":'<rect x="3" y="9" width="18" height="11" rx="1.5"/><path d="M6 9 16 3M15.5 14.5h2.5"/><circle cx="8.5" cy="14.5" r="2.8"/>',
"lys":'<path d="M9 3h6l1 4-2 2v11a1 1 0 0 1-1 1h-2a1 1 0 0 1-1-1V9L8 7z"/><path d="M8 7h8M12 12v2"/>',
"varme":'<path d="M4 7c3-2 5 2 8 0s5-2 8 0v12c-3-2-5 2-8 0s-5-2-8 0z"/><path d="M4 13c3-2 5 2 8 0s5-2 8 0"/>',
"gryde":'<path d="M5 9h14v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2zM3 11h2M19 11h2M8 21l1-3M16 21l-1-3M9 6c0-1.5 1.5-1.5 1.5-3M13.5 6c0-1.5 1.5-1.5 1.5-3"/>',
"kors":'<rect x="3" y="7" width="18" height="13" rx="1.5"/><path d="M9 7V4h6v3M12 10.5v6M9 13.5h6"/>',
"toilet":'<circle cx="9" cy="9" r="5"/><circle cx="9" cy="9" r="1.5"/><path d="M14 9v11l2-1.2L18 20V8M9 4h5a4 4 0 0 1 4 4"/>',
"kasse":'<path d="M3 8l9-4 9 4v9l-9 4-9-4z"/><path d="M3 8l9 4 9-4M12 12v9"/>',
"liste":'<rect x="5" y="3" width="14" height="18" rx="1.5"/><path d="M8 9l1.2 1.2L11.5 8M8 15l1.2 1.2 2.3-2.2M14 9.5h2.5M14 15.5h2.5"/>',
"regn":'<rect x="5" y="3" width="14" height="18" rx="1.5"/><path d="M8 7h8M8.5 12h.01M12 12h.01M15.5 12h.01M8.5 16h.01M12 16h.01M15.5 16h.01"/>',
"test":'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
"sirene":'<path d="M7 17v-5a5 5 0 0 1 10 0v5M4 20.5h16M5.5 17h13M12 3v1.5M4.5 6l1.2 1M19.5 6l-1.2 1"/>',
"plan":'<path d="M5 3h10l4 4v14H5zM15 3v4h4M8 12h8M8 16h5"/>',
"brev":'<rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="M3 7l9 6 9-6"/>',
"hus":'<path d="M3 12l9-8 9 8M6 10v10h12V10M10 20v-5h4v5"/>',
"blok":'<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M9 7h1M14 7h1M9 11h1M14 11h1M9 15h1M14 15h1M11 21v-3h2v3"/>',
"familie":'<circle cx="8" cy="7" r="3"/><circle cx="17" cy="10" r="2.2"/><path d="M2.5 20c0-4 2-7 5.5-7s5.5 3 5.5 7M14 20c0-3 1-5 3-5s4 2 4 5"/>',
"penge":'<rect x="3" y="6" width="18" height="12" rx="1.5"/><circle cx="12" cy="12" r="2.8"/><path d="M6 9v.01M18 15v.01"/>',
"lyn":'<path d="M13 3 5 13.5h6L10 21l8.5-11H12z"/>',
"rygsæk":'<path d="M6 10a6 6 0 0 1 12 0v10H6zM9 4.5V3h6v1.5M9 20v-5h6v5M9.5 10h5"/>',
"tank":'<rect x="3" y="5" width="18" height="10" rx="5"/><path d="M6 15v3M18 15v3M12 15v2.5M10.5 17.5h3M12 20.5v.01M9 8.5h6"/>',
"tavle":'<rect x="4" y="4" width="16" height="11" rx="2"/><path d="M8 8h8M8 11h5M8 15v5M16 15v5"/>',
"kurv":'<path d="M3 4h2.2l2 11h10.3l2-8H6.2"/><circle cx="9" cy="19" r="1.4"/><circle cx="16.5" cy="19" r="1.4"/>',
"bil":'<path d="M3 6h11v10H3zM14 9.5h3.5L21 13v3h-7"/><circle cx="7" cy="17" r="1.8"/><circle cx="17" cy="17" r="1.8"/>',
"hvad":'<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .8-1 1.7M12 16.5v.01"/>',
}
def ik(n): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IK[n]}</svg>'
LOGO = '<svg viewBox="0 0 34 34" aria-hidden="true"><rect width="34" height="34" rx="11" fill="#155443"/><g fill="#4f9580"><rect x="7.5" y="7.5" width="8.5" height="8.5" rx="2.8"/><rect x="18" y="7.5" width="8.5" height="8.5" rx="2.8"/><rect x="7.5" y="18" width="8.5" height="8.5" rx="2.8"/></g><rect x="18" y="18" width="8.5" height="8.5" rx="2.8" fill="#ffcb52"/></svg>'

NAV = [
("Kom i gang", [("hvad-er-prepping","hvad","Hvad er prepping?","Start her, hvis det er nyt for dig"),
 ("forberedt-paa-kriser","brev","Pjecen fra myndighederne","Det nye i december 2026, kort fortalt"),
 ("tjekliste","liste","Tjekliste til tre døgn","Kryds af, og se hvad du mangler"),
 ("prepping-paa-budget","penge","Prepping på budget","Det vigtigste for 250, 500 og 1.000 kroner"),
 ("boern-aeldre-og-dyr","familie","Børn, ældre og dyr","Det ekstra, de har brug for"),
 ("lejlighed","blok","Beredskab i lejlighed","Når der hverken er kælder eller have")],
 ("koebenhavn","hvad-er-prepping","Helt ny? Start her, det tager fem minutter")),
("Udstyr og forråd", [("vand","vand","Vand","Dunke, holdbarhed og rensning"),
 ("noedmad","mad","Nødmad","Indkøbslisten og den frysetørrede mad"),
 ("noedradio","radio","Nødradio","Vi har sammenlignet seks modeller"),
 ("lys-og-stroem","lys","Lys og strøm","Lygter, batterier og powerbanks"),
 ("madlavning-uden-stroem","gryde","Madlavning uden strøm","Brændere, og hvor de må bruges"),
 ("foerstehjaelp-og-medicin","kors","Førstehjælp og medicin","Kassen, syvdagesreglen og jodtabletter"),
 ("toilet-og-hygiejne","toilet","Toilet og hygiejne","Når der ikke kan skylles ud"),
 ("beredskabskasse","kasse","Færdige beredskabskasser","Er de pengene værd?")],
 ("radio","noedradio","Hvilken nødradio passer til dig?")),
("Når det sker", [("stroemafbrydelse","lyn","Strømmen er gået","Time for time, fra minut ét til tredje døgn"),
 ("tryghedspunkter","hus","Vand og tryghedspunkter","Se, hvor du kan gå hen i din kommune"),
 ("luftalarm","sirene","Sirener og luftalarm","Lær de tre signaler at kende"),
 ("varme-uden-stroem","varme","Hold varmen","Tæpper, tøj og ét varmt rum"),
 ("kontanter-og-betaling","penge","Betaling under nedbrud","Kort, kontanter og pinkoder"),
 ("evakueringstaske","rygsæk","Evakueringstasken","Hvis du skal hjemmefra i en fart"),
 ("p4-frekvenser","radio","P4 på FM","Find din frekvens, før du får brug for den")],
 ("elmast","stroemafbrydelse","Er strømmen gået lige nu? Se hvad du gør først")),
("Værktøjer", [("beregner","regn","Beredskabsberegneren","Præcise mængder til din husstand"),
 ("beredskabstest","test","Hvor længe klarer du dig?","Otte spørgsmål, svar i timer"),
 ("kriseplan","plan","Familiens kriseplan","Udfyld, print, hæng på køleskabet"),
 ("p4-frekvenser","radio","P4-finderen","Vælg by, få frekvens")],
 ("nat-hus","beregner","Regn dit behov ud på et minut")),
]
def nav():
    ud = []
    for i, (t, punkter, (b, href, tekst)) in enumerate(NAV):
        li = "".join(f'<li><a href="/{s}/">{ik(i_)}<div><b>{n}</b><span>{d}</span></div></a></li>' for s, i_, n, d in punkter)
        ud.append(f'<li><button class="m" type="button" aria-expanded="false" aria-controls="m{i}">{t}<span class="pil"></span></button><div class="mega" id="m{i}"><div class="r"><div class="links"><ul>{li}</ul></div><a class="foto" href="/{href}/"><img src="/assets/img/{b}-480.webp" alt="" width="480" height="225" loading="lazy">{tekst}</a></div></div></li>')
    return "".join(ud)

def link(v):
    b = BUTIK[v["butik"]]
    return f'https://www.partner-ads.com/dk/klikbanner.php?bannerid={b["banner"]}&partnerid=29233&htmlurl={b["base"]}{v["sti"]}'

def vare(k, rek=None, smal=False):
    v = VARER[k]; b = BUTIK[v["butik"]]
    lev = f'<span class="lev">{ik("bil")}Levering {b["lev"]}</span>' if b["lev"] and v["lager"] else ""
    knap = ik("kurv")+"Køb nu" if v["lager"] else "Tjek lager"
    r = f'<span class="rek">{rek}</span>' if rek else ""
    ud = "" if v["lager"] else " udsolgt"
    hv = f'{lev}Annonce, fra {b["navn"]}' if v["lager"] else f'Annonce. Udsolgt hos {b["navn"]} ved seneste tjek'
    return (f'<div class="vare{ud}{" smal" if smal else ""}"><img class="vb" src="{e(v["billede"])}" alt="{e(v["navn"])}" width="112" height="112" loading="lazy" decoding="async" referrerpolicy="no-referrer-when-downgrade">'
            f'<div>{r}<p class="vn">{e(v["navn"])}</p><p>{e(v["kort"])}</p></div>'
            f'<div class="køb"><span class="pris">{kr(v["pris"])}</span><a class="knap" href="{e(link(v))}" target="_blank" rel="sponsored nofollow noopener" data-vare="{k}">{knap}<span class="sk">: {e(v["navn"])} hos {b["navn"]} (åbner i nyt vindue)</span></a><span class="hvor">{hv}</span></div></div>')
def trevarer(*ks, rek=None):
    rek = rek or {}
    return '<div class="trevare">' + "".join(vare(k, rek.get(k)) for k in ks) + '</div>'
def tekstlink(k, tekst):
    return f'<a href="{e(link(VARER[k]))}" target="_blank" rel="sponsored nofollow noopener" data-vare="{k}">{tekst}</a>'
def pris(k): return kr(VARER[k]["pris"])

def fold(q, a, aaben=False):
    return f'<details class="fold"{" open" if aaben else ""}><summary>{q}<span class="pil"></span></summary><div>{a}</div></details>'
def faq(par): return "".join(fold(q, f"<p>{a}</p>") for q, a in par)
def farlig(t, x): return f'<div class="farlig" role="note"><p><b>{t}</b>{x}</p></div>'
def tip(t, x): return f'<div class="tip"><p><b>{t}</b> {x}</p></div>'
def tabel(hoved, raekker):
    return '<div class="tabel" tabindex="0" role="region" aria-label="Tabel"><table><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in hoved) + '</tr></thead><tbody>' + "".join('<tr>' + "".join(f'<td>{c}</td>' for c in r) + '</tr>' for r in raekker) + '</tbody></table></div>'
def foto(n, alt, sizes="(max-width:980px) 100vw, 560px", ivrig=False, kl=""):
    w = {"rygsaek": [500], "mad": [1060, 900, 480]}.get(n, [1440, 900, 480])
    if n == "mad": w = [900, 480]
    ss = ", ".join(f"/assets/img/{n}-{x}.webp {x}w" for x in w)
    hw = {"rygsaek": (500, 614), "mad": (900, 360)}.get(n, (900, 421))
    l = 'fetchpriority="high"' if ivrig else 'loading="lazy"'
    return f'<img src="/assets/img/{n}-{w[min(1,len(w)-1)]}.webp" srcset="{ss}" sizes="{sizes}" alt="{e(alt)}" width="{hw[0]}" height="{hw[1]}" {l} decoding="async"{kl}>'

ORG = {"@type": "Organization", "@id": DOM+"/#org", "name": "Prepping Danmark", "url": DOM+"/", "logo": DOM+"/assets/img/ikon-512.png"}
def slug_id(t):
    t = re.sub("<[^>]+>", "", t).lower()
    for a, b in (("æ","ae"),("ø","oe"),("å","aa")): t = t.replace(a, b)
    return re.sub("[^a-z0-9]+", "-", t).strip("-")[:60]
def side(slug, titel, desc, krop, ld=None, billede="koebenhavn", script="", noindex=False, kl=""):
    url = DOM + ("/" if not slug else f"/{slug}/")
    g = [ORG, {"@type":"WebSite","@id":DOM+"/#web","url":DOM+"/","name":"Prepping Danmark","inLanguage":"da-DK","publisher":{"@id":DOM+"/#org"}}] + (ld or [])
    robots = '<meta name="robots" content="noindex,follow">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'
    pre = '<link rel="preload" as="image" href="/assets/img/nat-hus-900.webp" imagesrcset="/assets/img/nat-hus-1440.webp 1440w, /assets/img/nat-hus-900.webp 900w" imagesizes="max(100vw,1480px)">' if not slug else ""
    return f'''<!doctype html>
<html lang="da">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titel)}</title>
<meta name="description" content="{e(desc)}">
{robots}
<link rel="canonical" href="{url}">
<meta property="og:type" content="{'website' if not slug else 'article'}"><meta property="og:locale" content="da_DK"><meta property="og:site_name" content="Prepping Danmark">
<meta property="og:title" content="{e(titel)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{DOM}/assets/img/og-{billede}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#155443">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/img/ikon-180.png"><link rel="manifest" href="/site.webmanifest">
<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/figtree-latin-wght-normal.woff2" crossorigin><link rel="preload" as="font" type="font/woff2" href="/assets/fonts/rubik-latin-wght-normal.woff2" crossorigin>
{pre}<link rel="stylesheet" href="/assets/css/stil.css?v={ver('assets/css/stil.css')}">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False,separators=(",",":"))}</script>
</head>
<body{kl}>
<a class="hop" href="#indhold">Spring til indhold</a>
<header class="top"><div class="r"><a class="logo" href="/">{LOGO}Prepping Danmark</a>
<button class="burger" type="button" aria-expanded="false" aria-controls="nav" aria-label="Menu"><i></i><i></i><i></i></button>
<nav aria-label="Hovedmenu" style="display:contents"><ul class="nav" id="nav">{nav()}<li class="mob"><a class="knap" href="/tjekliste/">Åbn min tjekliste</a></li></ul></nav>
<a class="min" href="/tjekliste/">Min liste <i data-min>0/12</i></a></div></header>
<main id="indhold">{krop}</main>
<footer class="bund"><div class="r"><div class="g">
<div><a class="logo" href="/">{LOGO}Prepping Danmark</a><p>Gode råd til at klare et par dage uden strøm og vand. Bygger på myndighedernes anbefalinger.</p><p>Akut fare? Ring 112.</p></div>
<div><b>Forrådet</b><ul><li><a href="/vand/">Vand</a></li><li><a href="/noedmad/">Nødmad</a></li><li><a href="/noedradio/">Nødradio</a></li><li><a href="/beredskabskasse/">Beredskabskasser</a></li></ul></div>
<div><b>Værktøjer</b><ul><li><a href="/beregner/">Beregner</a></li><li><a href="/tjekliste/">Tjekliste</a></li><li><a href="/kriseplan/">Kriseplan</a></li><li><a href="/tryghedspunkter/">Tryghedspunkter</a></li><li><a href="/guides/">Alle guides</a></li></ul></div>
<div><b>Om siden</b><ul><li><a href="/om-os/">Redaktionen</a></li><li><a href="/om-os/#saadan-tjener-vi-penge">Sådan tjener vi penge</a></li><li><a href="/privatliv/">Privatliv og cookies</a></li><li><a href="https://kriseinformation.dk/" rel="noopener">Kriseinformation.dk</a></li></ul></div>
</div><p class="nederst">Prepping Danmark er en uafhængig side og ikke en myndighed. Links mærket annonce giver os provision, hvis du køber. Det ændrer ikke din pris. Priser er hentet {dato(DATA["opdateret"])} og kan være ændret i butikken.</p></div></footer>
{script}<script src="/assets/js/app.js?v={ver('assets/js/app.js')}" defer></script>
</body></html>'''

def artikel(slug, kat, navn, titel, desc, h1, man, billede, alt, kort, krop, kilder, videre, spm=None, reklame=True, laes=None, vaerktoej=False):
    """En guide. videre = (slug, overskrift, tekst, knap, billede)"""
    toc = []
    def h2(m):
        t = m.group(1); i = slug_id(t); toc.append((i, re.sub("<[^>]+>", "", t))); return f'<h2 id="{i}">{t}</h2>'
    if spm: krop += "<h2>Spørgsmål og svar</h2>" + faq(spm)
    krop = re.sub(r"<h2>(.*?)</h2>", h2, krop)
    ord_ = len(re.sub("<[^>]+>", " ", krop).split()); minut = max(2, round(ord_/210))
    tl = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    k = "".join(f"<li>{x}</li>" for x in kort)
    kil = "".join(f'<li><a href="{u}" rel="noopener">{t}</a></li>' for t, u in kilder)
    vs, vo, vt, vk, vb = videre
    ann = '<p class="ann ingenprint">Siden indeholder annoncelinks. <a href="/om-os/#saadan-tjener-vi-penge">Sådan virker det</a>.</p>' if reklame else ""
    c = f'''<div class="r"><nav class="sti" aria-label="Brødkrumme"><ol><li><a href="/">Forside</a></li><li><a href="/guides/">Guides</a></li><li aria-current="page">{navn}</li></ol></nav>
<header class="ahoved"><div><h1>{h1}</h1><p class="man">{man}</p><p class="af">Af <a href="/om-os/" rel="author">Redaktionen</a>. Opdateret <time datetime="{OPDATERET}">{dato(OPDATERET)}</time>. {minut} min. læsning.</p></div>{foto(billede, alt, ivrig=True)}</header>
<div class="artikel"><details class="toc" open><summary>På denne side<span class="pil"></span></summary><b>På denne side</b><ol>{tl}</ol></details>
<article class="krop">{ann}<div class="kort"><h2>Kort fortalt</h2><ul>{k}</ul></div>{krop}
<aside class="videre"><div><h2>{vo}</h2><p>{vt}</p><a class="knap" href="/{vs}/">{vk}</a></div><img src="/assets/img/{vb}-480.webp" alt="" width="480" height="225" loading="lazy"></aside>
<section class="kilder"><p><b>Kilder</b></p><ul>{kil}</ul></section></article></div></div>'''
    url = f"{DOM}/{slug}/"
    ld = [{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Forside","item":DOM+"/"},{"@type":"ListItem","position":2,"name":"Guides","item":DOM+"/guides/"},{"@type":"ListItem","position":3,"name":navn,"item":url}]},
      {"@type":"Article","headline":re.sub("<[^>]+>","",h1)[:110],"description":desc,"image":f"{DOM}/assets/img/og-{billede}.jpg","datePublished":UDGIVET,"dateModified":OPDATERET,"inLanguage":"da-DK","author":{"@type":"Organization","name":"Redaktionen, Prepping Danmark","url":DOM+"/om-os/"},"publisher":{"@id":DOM+"/#org"},"mainEntityOfPage":url}]
    if spm: ld.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":re.sub("<[^>]+>","",q),"acceptedAnswer":{"@type":"Answer","text":re.sub("<[^>]+>","",a)}} for q,a in spm]})
    if vaerktoej: ld.append({"@type":"WebApplication","name":navn,"url":url,"applicationCategory":"UtilitiesApplication","operatingSystem":"Alle","offers":{"@type":"Offer","price":"0","priceCurrency":"DKK"}})
    return dict(slug=slug, kat=kat, navn=navn, titel=titel, desc=desc, billede=billede, alt=alt, man=man, html=side(slug, titel, desc, c, ld, billede))
