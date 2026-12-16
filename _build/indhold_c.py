import json, os, urllib.parse
from skabelon import *
from indhold_a import K_PJECE, K_HJEM
from steder import STEDER, KOMMUNER, TJEKKET
KORT = json.load(open(os.path.join(ROD, "_build/kort.json"), encoding="utf-8"))
K_RAND = ("Randers Kommune: beredskabsplan for vandforsyning (pdf)","https://www.randers.dk/media/1fkjyzf3/beredskabsplan-for-vandforsyning_051125_mln.pdf")
K_DR1 = ("DR: kommuner og politi efterlyser klare planer","https://www.dr.dk/nyheder/indland/hvad-goer-du-hvis-du-ikke-kan-ringe-112-kommuner-og-politi-efterlyser-klare-planer-hvad-de-skal")
K_DR2 = ("DR: 10 ting du skal vide om dit hjemmeberedskab","https://www.dr.dk/nyheder/indland/er-du-klar-til-tre-doegn-uden-stroem-og-vand-10-ting-du-skal-vide-om-dit-hjemmeberedskab")
antal = sum(len(v[3]) for v in STEDER.values())
def maps(n, a): return "https://www.google.com/maps/search/?api=1&amp;query=" + urllib.parse.quote(f"{n}, {a}, Danmark")
def sted(k):
    st, o, t, l, kn, ku = STEDER[k]
    li = "".join(f'<li><a href="{maps(n,a)}" rel="noopener" target="_blank"><b>{e(n)}</b><span>{e(a)}</span></a></li>' for n, a in l)
    return f'<p class="maerke {st}">{dict(klar="Kommunen har meldt ud",undervejs="På vej",info="Kun digital besked")[st]}</p><h3>{k}: {o}</h3><p>{t}</p>{f"<ul class=adr>{li}</ul>" if li else ""}<p class="note">Kilde: <a href="{ku}" rel="noopener">{kn}</a>. Tjekket {dato(TJEKKET)}.</p>'
prik = ""
for k, (x, y) in KORT["p"].items():
    if k not in STEDER: continue
    st = STEDER[k][0]
    if st == "info": continue
    h, dx = ("end", -10) if k in ("Kalundborg","Assens","Nordfyn","Hillerød") else ("start", 10); y2 = y+4
    if k == "Helsingør": h, dx, y2 = "start", -20, y-12
    if k == "Nyborg": h, dx, y2 = "middle", 0, y-11
    if k == "Svendborg": h, dx, y2 = "middle", 0, y+19
    prik += f'<a href="#sted-{slug_id(k)}" data-kommune="{k}" class="{st}"><circle cx="{x}" cy="{y}" r="15" fill="transparent"/><circle class="p" cx="{x}" cy="{y}" r="6.5"/><text x="{x+dx}" y="{y2}" text-anchor="{h}">{k.split("-")[0]}</text></a>'
kort = f'<svg class="dk" viewBox="0 0 304 316" role="group" aria-label="Danmarkskort med kommuner, der har meldt steder ud"><path class="land" d="{KORT["d"]}"/><rect x="204" y="38" width="98" height="60" rx="18" class="boks"/>{prik}</svg>'
valg = "".join(f'<option{" data-har" if k in STEDER else ""}>{k}</option>' for k in KOMMUNER)
finder = f'''<div class="vt stedfinder" id="sf"><div class="sfk">{kort}<p class="forkl"><i class="klar"></i> Meldt ud <i class="undervejs"></i> På vej</p></div>
<div><label for="sfv">Hvilken kommune bor du i?</label><select id="sfv"><option value="">Vælg kommune</option>{valg}</select><div class="svar" id="sfs" aria-live="polite"><h3>Vælg din kommune, eller tryk på kortet</h3><p>Vi har fundet oplysninger fra {len(STEDER)} kommuner indtil videre og fylder flere på. Er din ikke med endnu, får du at vide, hvor du kan starte.</p></div></div></div>'''
TRAPPE = [("blaa","vand","Døgn 1 til 3","Brug det, du har hjemme","Vand, mad og varme i dit eget skab. Det er det, myndighederne regner med."),
("groen","tank","Hvis hanen bliver tør","Hent vand ved en tank","Der kan blive stillet vandtanke op et centralt sted. Du skal selv have en dunk med."),
("gul","tavle","Hvis nettet er dødt","Læs nyt på en tavle","Et informationspunkt er en tavle eller et opslag ved for eksempel skolen eller biblioteket."),
("rosa","hus","Hvis det trækker ud","Gå til et tryghedspunkt","Et bemandet sted med information og hjælp. Nogle steder måske også varme og vand.")]
trappe = '<ol class="trappe">' + "".join(f'<li class="{f}"><span class="ikon">{ik(i)}</span><small>{n}</small><b>{o}</b><p>{t}</p></li>' for f,i,n,o,t in TRAPPE) + '</ol>'
HVEM = [("tavle","Kommunen","Har beredskabsplanen. Beslutter sammen med krisestaben, hvor tanke og tryghedspunkter skal være."),
("dråbe","Vandværket","Finder fejlen, skaffer nødvand og fortæller, hvilke veje der er ramt. Bør også have sin egen plan."),
("radio","DR P4","Sender myndighedernes beskeder på FM, også når nettet er nede."),
("familie","Dig","Har vand til tre døgn, en tom dunk og en radio. Og et øje på naboen.")]
hvem = '<div class="hvem">' + "".join(f'<div><span class="ikon">{ik(i if i!="dråbe" else "vand")}</span><p><b>{n}</b>{t}</p></div>' for i,n,t in HVEM) + '</div>'
alle = "".join(f'<details class="fold" id="sted-{slug_id(k)}" data-sted="{k}"><summary>{k}<span class="pil"></span></summary><div>{sted(k)}</div></details>' for k in STEDER)

C = [artikel("tryghedspunkter","Når det sker","Vand og tryghedspunkter","Tryghedspunkter: hvor kan du hente vand og få hjælp?",
"Find tryghedspunkter og informationspunkter i din kommune, se hvor nødvandet kommer fra, og hvad du skal have med. Med kort og adresser.",
"Hvor kan du hente vand og få hjælp?","Hvis hanen er tør, eller strømmen er væk i dagevis, er der en plan. Her ser du, hvem der gør hvad, og om din kommune har meldt steder ud.",
"koebenhavn","Københavnsk torv i aftenlys",
["Klar dig selv de første tre døgn. Så har kommunen tid til at få hjælpen på plads.",
 "Steder med nødvand bliver som regel først meldt ud, når det sker. Hør P4, og hold øje med kommunen og vandværket.",
 f"Nogle kommuner har allerede meldt faste steder ud. Vi har samlet {antal} steder herunder."],
f'''<h2>Så enkelt hænger det sammen</h2>{trappe}
<p>De tre døgn er ikke en åbningstid. Et tryghedspunkt kan åbne før eller senere, eller slet ikke. Det afhænger af, hvad der er sket, og hvad kommunen beslutter.</p>
<h2>Find stederne i din kommune</h2>{finder}
<p>Der findes ikke én samlet liste for hele landet, og der er heller ingen fælles regler for, hvor mange steder en kommune skal have. Derfor er der stor forskel. Vi fylder løbende flere kommuner på.</p>
<h2>Hvor kommer vandet fra, når hanen er tør?</h2>
<p>Kommunen skal have en plan for det, og vandværkerne er med i den. I Randers' plan skal nødvandet være på plads inden for få timer. Det sker med tankvogne eller mobile tanke på centrale steder, og du skal selv tage en beholder med. De mest sårbare får vand først.</p>
<p>De præcise steder står normalt ikke i planen, for de afhænger af, hvilke veje der mangler vand. Sådan får du det at vide:</p>
<ol><li>Vandværkets hjemmeside, ofte med et kort over de veje, der er ramt.</li><li>Kommunens hjemmeside og Facebook.</li><li>P4 på FM, hvis nettet er væk. <a href="/p4-frekvenser/">Find din frekvens</a>.</li><li>Tavlen eller opslaget ved dit nærmeste informationspunkt.</li></ol>
{tip("Gør det i dag:","Find ud af, hvad dit vandværk hedder. Det står på vandregningen. Mange vandværker har en sms-tjeneste, du kan melde dig til.")}
<h2>Hvem gør hvad?</h2>{hvem}
<h2>Tavle eller tryghedspunkt: hvad er forskellen?</h2>
{tabel(["","Informationspunkt","Tryghedspunkt"],[["Hvad er det?","En tavle, et opslag eller en skranke","Et bemandet sted, for eksempel en skole eller et kulturhus"],["Hvornår?","Når kommunens normale kanaler ikke virker","Når krisestaben beslutter at åbne det"],["Hvad får du?","Nyt om strøm, vand og varme","Information og hjælp. Måske også varme og vand"],["Skal du blive der?","Nej, læs og gå hjem igen","Kun hvis du har brug for det"]])}
<p>Kommunerne bruger ordene lidt forskelligt. I Assens er informationspunkterne for eksempel bemandede. Og på Sejerø kunne folk få fat i myndighederne via walkie-talkie, da strømmen var væk i over et halvt døgn i maj 2026.</p>
<h2>Det skal du have med</h2>
<ul><li>En ren dunk eller flasker med låg. Ti liter er nemmere at bære end tyve.</li><li>Telefon, kabel og en powerbank.</li><li>Din medicin og et kort med navn, medicin og en pårørende.</li><li>Varmt tøj, lygte og lidt at spise.</li><li>Noget, børnene kan lave, mens I venter.</li></ul>
{vare("dunk20","God til at hente vand i",smal=True)}
<p>Du kan læse mere om <a href="/vand/">dunke og holdbarhed i vandguiden</a>. Og skriv gerne dit nærmeste sted ind i <a href="/kriseplan/">familiens kriseplan</a>, så alle ved, hvor det er.</p>
<h2>Alle de steder, vi har fundet</h2><p>Tryk på en adresse for at åbne den på kortet.</p>{alle}''',
[K_RAND,("Næstved Kommune: 22 informationstavler",STEDER["Næstved"][5]),("Kalundborg Kommune: fysiske informationspunkter",STEDER["Kalundborg"][5]),("Assens Kommune: 3-døgns beredskabsplan",STEDER["Assens"][5]),K_DR1,K_DR2,("TV2 Øst: her skal borgerne kunne få hjælp",STEDER["Ringsted"][5]),K_PJECE],
("kriseplan","Skriv stedet ned, mens du har det","Læg dit nærmeste tryghedspunkt ind i planen på køleskabet, sammen med mødested og numre.","Lav din kriseplan","boernevaerelse"),
[("Åbner tryghedspunkterne automatisk efter tre døgn?","Nej. Kommunens krisestab beslutter, hvornår og hvor de åbner. De tre døgn er den tid, myndighederne beder dig om at kunne klare dig selv."),
("Kan jeg få mad og vand på et tryghedspunkt?","Måske. Det er forskelligt fra kommune til kommune, og flere er stadig ved at finde ud af det. Regn ikke med det, men se det som en ekstra hjælp."),
("Hvad gør jeg, hvis jeg ikke selv kan hente vand?","Lav en aftale med en nabo eller familien nu. Får du hjemmehjælp, så spørg, hvad kommunens plan er for dig."),
("Er vandet fra en tank rent?","Tanken skal være godkendt til fødevarer, men følg altid de råd, der står på stedet. Er der en anbefaling om at koge vandet, så gør det."),
("Min kommune står ikke på listen. Har den så ingen plan?","Jo, kommunen skal have en beredskabsplan. Enten har den ikke meldt faste steder ud, eller også har vi ikke fundet dem endnu. Ring til borgerservice, og spørg.")],vaerktoej=True)]
