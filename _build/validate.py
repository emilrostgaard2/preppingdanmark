"""Stopper udgivelsen, hvis noget er i stykker."""
import os, re, sys, json, glob
from html.parser import HTMLParser
ROD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); UD = os.path.join(ROD, "_site")
fejl, adv, titler, descs, ind = [], [], {}, {}, {}
class P(HTMLParser):
    TOM = {"meta","link","img","input","br","hr","path","rect","circle","stop"}
    def __init__(s): super().__init__(); s.a=[]; s.ids=[]; s.img=[]; s.h1=0; s.stak=[]; s.rod=[]; s.h=[]
    def handle_starttag(s,t,a):
        d=dict(a)
        if "id" in d: s.ids.append(d["id"])
        if t=="a": s.a.append(d)
        if t=="img": s.img.append(d)
        if t=="h1": s.h1+=1
        if re.fullmatch("h[1-6]",t): s.h.append(int(t[1]))
        if t not in s.TOM: s.stak.append(t)
    def handle_startendtag(s,t,a): pass
    def handle_endtag(s,t):
        if t in s.TOM: return
        if not s.stak or s.stak[-1]!=t: s.rod.append(t)
        if t in s.stak:
            while s.stak.pop()!=t: pass
sider = {}
for f in glob.glob(UD+"/**/*.html", recursive=True):
    u = "/"+os.path.relpath(f,UD).replace("index.html",""); h=open(f,encoding="utf-8").read(); p=P(); p.feed(h); sider[u]=(h,p)
for u,(h,p) in sider.items():
    t=re.search("<title>(.*?)</title>",h).group(1).replace("&amp;","&"); d=re.search('name="description" content="(.*?)"',h).group(1)
    if u!="/404.html":
        if len(t)>62: adv.append(f"{u}: titel {len(t)} tegn")
        if not 80<=len(d)<=160: adv.append(f"{u}: beskrivelse {len(d)} tegn")
    if t in titler: fejl.append(f"{u}: samme titel som {titler[t]}")
    titler[t]=u
    if p.h1!=1: fejl.append(f"{u}: {p.h1} h1")
    if p.rod or p.stak: fejl.append(f"{u}: skæv html {p.rod[:4]} {p.stak[:4]}")
    dub={i for i in p.ids if p.ids.count(i)>1}
    if dub: fejl.append(f"{u}: dublerede id {dub}")
    for a,b in zip(p.h,p.h[1:]):
        if b-a>1: adv.append(f"{u}: overskrift springer h{a} til h{b}"); break
    for j in re.findall(r'<script type="application/(?:ld\+)?json"[^>]*>(.*?)</script>',h,re.S): json.loads(j)
    for d in p.img:
        if "alt" not in d: fejl.append(f"{u}: billede uden alt")
        for s in [d["src"]]+[x.split()[0] for x in d.get("srcset","").split(",") if x.strip()]:
            if s.startswith("/") and not os.path.exists(UD+s): fejl.append(f"{u}: mangler {s}")
    for a in p.a:
        l=a.get("href","")
        if l.startswith(("/","#")):
            s,_,x=l.partition("#"); s=s or u
            if s not in sider and not os.path.exists(UD+s): fejl.append(f"{u}: dødt link {l}"); continue
            if x and s in sider and x not in sider[s][1].ids: fejl.append(f"{u}: dødt anker {l}")
            if s!=u: ind.setdefault(s,set()).add(u)
        if "partner-ads" in l and "sponsored" not in a.get("rel",""): fejl.append(f"{u}: annoncelink uden sponsored")
    if "None" in re.sub("<[^>]+>","",h) : adv.append(f"{u}: ordet None i teksten")
for u in sider:
    if u!="/404.html" and len(ind.get(u,()))<2: adv.append(f"{u}: få interne links")
print("\n".join("ADVARSEL "+a for a in adv)); print("\n".join("FEJL "+f for f in fejl))
print(f"{len(sider)} sider, {len(fejl)} fejl, {len(adv)} advarsler"); sys.exit(bool(fejl))
