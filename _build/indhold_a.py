from skabelon import *
K_PJECE=("Forberedt på kriser, pjecen fra november 2026 (pdf)","https://kriseinformation.dk/media/o0qm0eoz/forberedt-paa-kriser-dansk.pdf")
K_HJEM=("Kriseinformation.dk: Opbyg dit hjemmeberedskab","https://kriseinformation.dk/hvad-kan-du-goere-inden-en-krise/opbyg-dit-hjemmeberedskab/")
K_BOL=("Videncentret Bolius: Sådan klarer I jer gennem strømsvigt","https://www.bolius.dk/noedberedskab-saadan-klarer-du-dig-gennem-stroemsvigt-99583")
K_CDC=("CDC: Mad efter strømafbrydelse (engelsk)","https://www.cdc.gov/disasters/psa/discarding_food_after_power_outage.html")
K_CO=("Sundhed.dk: Kulilteforgiftning","https://www.sundhed.dk/borger/sygdomme-a-aa/akutte-sygdomme/sygdomme/forgiftninger/kulilteforgiftning/")
K_MAST=("Ingeniøren: Strømsvigt kan lukke dansk mobilnet","https://ing.dk/artikel/stroemsvigt-kan-lukke-dansk-mobilnet-193368")
K_LUFT=("Kriseinformation.dk: Sådan skal du forholde dig ved en luftalarm","https://kriseinformation.dk/hvad-goer-myndighederne/varsling-i-danmark/saadan-skal-du-forholde-dig-ved-en-luftalarm/")
K_JOD=("Sundhedsstyrelsen: Husk jodtabletter til hjemmeberedskabet","https://via.ritzau.dk/pressemeddelelse/15320374/husk-jodtabletter-til-hjemmeberedskabet?lang=da")
K_MSSB=("Ministeriet for Samfundssikkerhed og Beredskab: Nye anbefalinger lander i danskernes postkasser","https://mssb.dk/nyheder/nyhedsarkiv/2026/november/forberedt-paa-kriser-nye-anbefalinger-lander-i-danskernes-postkasser/")
INDE=farlig("Brænd aldrig gas, sprit eller kul af indendørs","Grill, stormkøkken og gasbrænder udvikler kulilte. Den kan hverken ses eller lugtes, og den slår ihjel. Det gælder også i garagen, i teltet og med vinduet åbent. Ved hovedpine, kvalme eller svimmelhed: ud i frisk luft, og ring 112.")
A=[]
A.append(artikel("hvad-er-prepping","Kom i gang","Hvad er prepping?","Hvad er prepping? Den rolige danske udgave","Prepping betyder at forberede sig. Se hvad det går ud på i Danmark, hvorfor tre døgn er målet, og hvordan du er i gang på en halv time.",
"Hvad er prepping, og hvad skal du egentlig have?",
"Glem alt om bunkere. Prepping er bare at have vand, mad og lys hjemme, så du kan klare et par dage, hvis strømmen går.",
"koebenhavn","Gammel Strand i København en vinteraften med sne og gadelygter",
["Ordet kommer af det engelske <i>prepare</i>, at forberede sig.","Myndighedernes mål er tre døgn på egen hånd for hele husstanden.","Det meste har du allerede. Vand, en FM-radio og kontanter er det, der oftest mangler."],
f'''<h2>Prepping på dansk</h2>
<p>I amerikanske tv-serier er en prepper en mand med en kælder fuld af dåser. Den danske virkelighed er langt mere jordnær. Her er prepping det samme som et godt hjemmeberedskab: Du kan spise, drikke, holde varmen og følge med i nyhederne i tre dage, selv om strømmen, vandet eller betalingskortene svigter.</p>
<p>Tallet tre er ikke tilfældigt. Når de fleste kan klare sig selv de første døgn, kan myndighederne bruge kræfterne på dem, der ikke kan, og på at få samfundet i gang igen. Så du hjælper faktisk også andre ved at have lidt på lager.</p>
<h2>Hvad er det, man forbereder sig på?</h2>
<p>Som regel er det noget ret almindeligt: en storm, der vælter en ledning, et vandværk med forurening, et nedbrud på betalingskort eller et cyberangreb, der lægger et system ned i nogle timer. Det gode er, at du skal bruge de samme få ting næsten hver gang. Du skal bare kunne undvære strøm, vand og butikker et stykke tid.</p>
{tip("Godt at vide:","Er du klar til tre døgn uden strøm, er du også klar til næsten alt det andet. Derfor er <a href='/stroemafbrydelse/'>strømafbrydelsen</a> den bedste øvelse.")}
<h2>De syv ting, det hele handler om</h2>
<ol><li><b>Vand.</b> Tre liter pr. person i døgnet. Det er <a href="/vand/">nemt at få styr på</a> og svært at undvære.</li><li><b>Mad</b>, der kan stå uden køleskab, og som du faktisk kan lide. <a href="/noedmad/">Vores indkøbsliste</a> passer i to poser fra supermarkedet.</li><li><b>Lys og strøm.</b> Lygter, batterier og en powerbank, der er ladet op.</li><li><b>En radio</b> med FM. Når mobilnettet er nede, er det <a href="/noedradio/">den, du får besked på</a>.</li><li><b>Varme.</b> Tæpper, dyner og en plan om at samles i ét rum.</li><li><b>Medicin og hygiejne.</b> Husk også poser til <a href="/toilet-og-hygiejne/">et toilet uden vand</a>.</li><li><b>Kontanter og en aftale.</b> Hvem henter børnene, og hvor mødes I, hvis telefonen er død?</li></ol>
<h2>Kom i gang på en halv time</h2>
<p>Begynd med det, der er gratis. Skyl tre-fire sodavandsflasker grundigt, fyld dem fra hanen, og stil dem bagerst i skabet. Find lommelygten, og se om den virker. Lad powerbanken op. Skriv de fem vigtigste telefonnumre på et stykke papir. Så er du allerede godt i gang.</p>
<p>Næste gang du handler, køber du lidt ekstra af det, du alligevel spiser. Først derefter giver det mening at købe udstyr, og her er rækkefølgen vigtig. Vi har lagt den op efter pengepungen i guiden til <a href="/prepping-paa-budget/">prepping på budget</a>.</p>
{vare("radio10","Første ting at købe")}
<h2>Skal man være bange?</h2>
<p>Nej. Du har jo også en røgalarm uden at gå og vente på en brand. For mange giver det bare lidt ro i maven at have styr på det. Bliver tankerne alligevel tunge, har Kriseinformation.dk gode råd om mental trivsel, og vi har samlet råd til at <a href="/boern-aeldre-og-dyr/">tale med børn om det</a> uden at gøre dem utrygge.</p>''',
[("Ordforklaring og baggrund, Lex.dk","https://lex.dk/Beredskabsministeriets_kriser%C3%A5d_til_borgerne"),K_HJEM,("Bolius: Klar til krise","https://www.bolius.dk/klar-til-krise-saadan-forbereder-vi-os-derhjemme-100188")],
("beredskabstest","Hvor længe klarer du dig i dag?","Otte hurtige spørgsmål. Du får et bud i timer og de tre ting, der rykker mest.","Tag testen","lanterne"),
[("Er det lovligt at være prepper i Danmark?","Ja. Myndighederne opfordrer direkte alle husstande til at have forsyninger til tre døgn."),("Hvad koster det at komme i gang?","De første skridt er gratis: vand på rene flasker, en opladet powerbank og en liste med telefonnumre. Med 500 kroner kan du dække vand, radio og lys for et par."),("Er tre døgn nok?","Det er myndighedernes anbefaling. Har du plads og råd, kan du roligt forlænge til en uge. Begynd med tre døgn, for resten er bare mere af det samme."),("Hvad er forskellen på prepping og beredskab?","I praksis ingen. Beredskab er det ord, myndighederne bruger. Prepping er det, folk søger på.")]))

A.append(artikel("forberedt-paa-kriser","Kom i gang","Pjecen Forberedt på kriser","Forberedt på kriser 2026: det nye i pjecen, kort fortalt","Alle husstande får pjecen i december 2026. Her er det nye: luftalarm, medicin til syv dage, 250 kr. i kontanter og råd om dækning.",
"Pjecen fra myndighederne: Det her er nyt i 2026",
"Den ligger i din digitale post, og den trykte udgave kommer i postkassen inden nytår. Her får du det vigtigste, kort fortalt.",
"nat-hus","Lys i to vinduer i et dansk hus en vinternat",
["Nyt varsel: luftalarm med hurtigt faldende toner. Den betyder: søg dækning nu.","Tager du fast medicin, er rådet nu syv dages forbrug derhjemme.","Hav cirka 250 kroner i kontanter pr. person og to forskellige betalingskort."],
f'''<h2>Hvorfor har alle fået den?</h2>
<p>Den 30. november 2026 præsenterede myndighederne <i>Forberedt på kriser – for dig og fællesskabet</i>. Pjecen er trykt i 3,2 millioner eksemplarer til alle husstande, og alle over 18 år får den også som Digital Post. Samme dag åbnede hjemmesiden Kriseinformation.dk. Pjecen afløser rådene fra 2024.</p>
<p>Grundtanken er den samme som før: Kan du klare dig selv i tre døgn, kan hjælpen nå frem til dem, der har mest brug for den.</p>
<h2>Det er nyt siden 2024</h2>
{tabel(["Emne","Rådet nu","Læs mere"],[["Luftalarm","Nyt sirenesignal med hurtigt faldende toner i 45 sekunder. Søg dækning med det samme.",'<a href="/luftalarm/">Hør de tre signaler</a>'],["Fast medicin","Syv døgns forbrug derhjemme. For anden medicin er det tre døgn.",'<a href="/foerstehjaelp-og-medicin/">Medicinguiden</a>'],["Kontanter","Cirka 250 kr. pr. person i mønter og små sedler og mindst to kort af forskellige mærker.",'<a href="/kontanter-og-betaling/">Betaling under nedbrud</a>'],["Digital sikkerhed","Myndigheder og banker beder aldrig om MitID eller kortoplysninger.","Se nedenfor"],["Falske historier","Stop op, tænk efter, og tjek kilden, før du deler.","Se nedenfor"]])}
<h2>Indkøbslisten, som pjecen ser den</h2>
<p>For én person i tre døgn foreslår pjecen ni liter vand og mad i denne størrelsesorden: 500 g knækbrød, 500 g havregryn, 500 g pasta eller couscous, 1,5 kg grøntsager på dåse, 300 g bælgfrugter, 300 g fisk på dåse og 100 g nødder. Dertil olie eller pesto, tørret frugt og lidt sødt.</p>
<p>Bor du flere sammen, er det hurtigt at regne forkert. <a href="/beregner/">Beregneren ganger op for dig</a> og tager hunden med.</p>
<h2>Det står der ikke i pjecen</h2>
<p>Myndighederne anbefaler ikke bestemte produkter, og derfor står der for eksempel bare "FM-radio med batterier, håndsving eller solceller". Men hvor stor skal dunken være, og hvad er forskellen på en radio til 150 og en til 700 kroner? Det har vi set på i <a href="/noedradio/">guiden til nødradioer</a> og <a href="/vand/">guiden til vand</a>.</p>
{vare("vandpakke","Dækker vandrådet for fire")}
<h2>Pas på svindlere, der udnytter det</h2>
<p>Når alle taler om beredskab, dukker de falske beskeder op. Tre faste regler holder dig fri af dem:</p>
<ul><li>Myndigheder og banker beder aldrig om at flytte penge, om MitID eller om kortoplysninger. Læg på, og ring selv op på det officielle nummer.</li><li>Klik ikke på links i sms'er og mails. Gå selv ind på siden.</li><li>Læs, hvad du godkender i MitID, hver gang.</li></ul>
<p>Er skaden sket, kan du ringe til Cyberhotline på 33 37 00 37.</p>
<h2>Tre spørgsmål, før du deler en historie</h2>
<p>Under en krise spreder rygter sig hurtigere end nyheder. Pjecen foreslår en lille pause. Er det lavet for at gøre mig vred eller bange? Hvem får noget ud af, at jeg deler det? Står det også hos DR, TV 2 eller en anden redaktion, jeg stoler på?</p>''',
[K_PJECE,K_MSSB,("BeredskabsInfo: Nye kriseråd bliver sendt til samtlige danske husstande","https://www.beredskabsinfo.dk/brandvaesen/nye-kriseraad-bliver-sendt-til-samtlige-danske-husstande/")],
("tjekliste","Gør pjecen til en liste, du kan krydse af","Vi har lavet rådene om til tolv punkter. Siden husker, hvor langt du er nået.","Åbn tjeklisten","mad"),
[("Skal jeg svare på brevet i min digitale post?","Nej. Pjecen er information. Beder en besked om dit MitID eller betaling, er den ikke fra myndighederne."),("Hvornår kommer den trykte pjece?","Den bliver omdelt til alle husstande i løbet af december 2026 og skal være fremme inden nytår."),("Er det lovpligtigt at have et hjemmeberedskab?","Nej, det er en anbefaling."),("Findes pjecen på andre sprog?","Ja, Kriseinformation.dk har en international afdeling, og pjecen er også oversat til dansk tegnsprog.")]))

def budget(nr):
    s={250:[("dunk20",1),("lygte",1)],500:[("dunk20",1),("radio10",1),("noedsove",1)],1000:[("vandpakke",1),("radio10",1),("pbbase",1),("lygte",1),("fa150",1)]}[nr]
    return s,sum(VARER[k]["pris"]*n for k,n in s)
def budgetliste(nr):
    s,_=budget(nr); return "<ul>"+"".join(f"<li>{tekstlink(k,VARER[k]['navn'])}<span>{kr(VARER[k]['pris']*n)}</span></li>" for k,n in s)+"</ul>"
A.append(artikel("prepping-paa-budget","Kom i gang","Prepping på budget","Prepping på budget: det vigtigste for 250, 500 og 1.000 kr.","Hvad skal du købe først? Tre færdige indkøb med dagens priser og en liste over alt det, der er gratis.",
"Prepping på budget: Hvad skal du købe først?",
"Du behøver ikke bruge en formue. Start med det, du har, og køb resten lidt ad gangen.",
"sylteglas","Hylder med sylteglas fyldt med grøntsager",
["Det første kan du gøre helt gratis i aften.","De første 500 kroner bør gå til vand, radio og lys.","De fleste mangler vand, ikke dyrt grej."],
f'''<h2>Gratis: gør det her i aften</h2>
<ul><li>Skyl plastflasker med skrå hals eller dunke grundigt, og fyld dem med vand fra hanen. Seks flasker à 1,5 liter dækker én person.</li><li>Saml lygter, stearinlys, tændstikker og batterier ét sted, som alle kender.</li><li>Lad powerbanken op, og skriv i kalenderen, at den skal lades igen om et halvt år.</li><li>Skriv de vigtigste numre ned, eller brug vores <a href="/kriseplan/">kriseplan til køleskabet</a>.</li><li>Tæl efter, hvor mange måltider der allerede står i skabet. Det er ofte flere, end man tror.</li></ul>
<h2>250 kroner: vand og lys</h2>
<p>En 20-liters dunk dækker to personer i tre døgn. Med en genopladelig lygte oveni er du allerede godt på vej.</p>
<div class="budget" style="grid-template-columns:1fr;border:1px solid var(--frost2);margin-bottom:1.6rem"><div style="background:none">{budgetliste(250)}<b>I alt {kr(budget(250)[1])} plus fragt</b></div></div>
<h2>500 kroner: nu kan du følge med</h2>
<p>Her kommer radioen med. Modellen har også lygte og powerbank, og derfor kan den erstatte lygten på dette trin. Nødsoveposen er for den, der fryser mest, eller til bilen.</p>
<div class="budget" style="grid-template-columns:1fr;border:1px solid var(--frost2);margin-bottom:1.6rem"><div style="background:none">{budgetliste(500)}<b>I alt {kr(budget(500)[1])} plus fragt</b></div></div>
<h2>1.000 kroner: en familie på fire</h2>
<p>To dunke, rensetabletter, radio, ekstra strøm, en lygte mere og et førstehjælpssæt. Bruger du supermarkedet til maden, er du i mål med de fleste af <a href="/tjekliste/">punkterne på tjeklisten</a>.</p>
<div class="budget" style="grid-template-columns:1fr;border:1px solid var(--frost2);margin-bottom:1.6rem"><div style="background:none">{budgetliste(1000)}<b>I alt {kr(budget(1000)[1])} plus fragt</b></div></div>
<h2>Her kan du spare</h2>
<p><b>Maden.</b> Frysetørret mad er let og holder længe, men konserves og knækbrød fra discountbutikken mætter lige så godt i tre dage. Køb ekstra af det, du spiser i forvejen, og brug det ældste først.</p>
<p><b>Soveposer.</b> Har du dyner og tæpper nok, behøver du dem ikke. Læs først, hvordan man <a href="/varme-uden-stroem/">holder ét rum varmt</a>.</p>
<p><b>Solceller.</b> Et lille panel på en powerbank lader meget langsomt i en dansk december. En powerbank, der er fyldt på forhånd, er vigtigere.</p>
<h2>Her skal du ikke spare</h2>
<p>Køb en dunk, der er beregnet til drikkevand. Køb en radio med rigtig FM og ikke kun DAB, for DR's beredskabsbeskeder kommer på P4 på FM. Og har du brændeovn eller gas, så køb en kuliltealarm som det allerførste.</p>
{vare("co")}''',
[K_HJEM,K_PJECE],
("beregner","Hvor meget skal du bruge helt præcist?","Skriv, hvor mange I er, og få liter, kilo og kroner på ét minut.","Åbn beregneren","vand"),
[("Kan man købe det hele brugt?","Meget af det. Stormkøkkener, uldtæpper, lanterner og termokander er gode brugtkøb. Vanddunke og medicin bør være nye."),("Er en færdig beredskabskasse billigere?","Ikke nødvendigvis, og forskellen er ofte lille. Har du allerede noget af udstyret, er det billigst at pakke selv. Vi har regnet på det i guiden til beredskabskasser.")]))

A.append(artikel("vand","Udstyr og forråd","Vand","Nødvand: hvor meget, hvor længe og i hvilken dunk?","3 liter pr. person i døgnet er reglen. Se hvor længe vand fra hanen holder, hvilken dunk du skal vælge, og hvornår det skal renses.",
"Vand: hvor meget, hvor længe og i hvad?",
"Vand er det vigtigste at have stående. Heldigvis er det også det billigste.",
"vand","En hånd fylder et glas med vand fra en køkkenhane",
["Tre liter pr. person i døgnet. Det er ni liter pr. person til tre døgn.","Vand fra hanen kan stå i flere måneder i en ren, lukket beholder, der er godkendt til fødevarer.","En 20-liters dunk dækker to personer. Er I fire, skal du bruge to."],
f'''<h2>Så meget skal du bruge</h2>
<p>De tre liter dækker det, du drikker, og lidt til madlavning. Vand til opvask, bad og toilet kommer oveni, og derfor er det en god idé at have en spand stående, der kan fyldes, hvis der kommer varsel om en lukning.</p>
{tabel(["Husstand","Tre døgn","En uge","Dunke à 20 liter"],[["1 person","9 liter","21 liter","1"],["2 personer","18 liter","42 liter","1"],["4 personer","36 liter","84 liter","2"],["5 personer","45 liter","105 liter","3"]])}
<p>Har du hund, så læg cirka halvanden liter oveni om dagen til en på 25 kilo. Det er vores tommelfingerregel og ikke en officiel norm. <a href="/beregner/">Beregneren</a> tager dyrene med.</p>
<h2>Hvor længe holder vandet?</h2>
<p>Vand fra en dansk hane kan holde sig i flere måneder, hvis beholderen er ren, lukket og godkendt til fødevarer. Stil den køligt og mørkt. Købt vand følger datoen på flasken.</p>
<ol><li>Vask dunken i varmt vand med lidt opvaskemiddel, og skyl, til det ikke skummer.</li><li>Lad vandet løbe, til det er koldt, og fyld dunken helt op.</li><li>Skriv datoen på med tusch.</li><li>Skift vandet et par gange om året. Brug det gamle til blomster eller gulvvask.</li></ol>
{tip("Husketrick:","Skift vandet, når vi stiller uret. Så husker du det to gange om året, og du kan tjekke batterierne samme dag.")}
<h2>Hvilken dunk skal du vælge?</h2>
<p>Spørg dig selv om to ting: Kan dunken stå fyldt et sted, og kan du løfte den? Tyve liter vejer tyve kilo.</p>
<h3>Foldbar dunk: til små hjem</h3><p>Den kan ligge i en skuffe. Du skal bare nå at fylde den, før vandet forsvinder. Brug den sammen med nogle fyldte flasker i skabet.</p>
{vare("dunk20","Bedste køb til prisen")}
<h3>Fast dunk: den står altid klar</h3><p>Har du kælder, bryggers eller garage, er den faste dunk den sikre løsning. Vandet står klar, også hvis det sker om natten.</p>
{vare("dunkfast")}
<h3>Mindre dunke: hvis du bor højt</h3><p>To dunke à ti liter er nemmere end én på tyve, når elevatoren ikke kører. Det er et af de råd, vi giver til <a href="/lejlighed/">beredskab i lejlighed</a>.</p>
{vare("dunk10")}
<h2>Skal vandet renses?</h2>
<p>Vand, du selv har tappet, skal ikke. Det er først nødvendigt, hvis dunkene er tomme, eller hvis myndighederne melder om forurening. Følg altid deres besked først, for ikke al forurening kan renses væk derhjemme.</p>
<ul><li><b>Kogning</b> slår bakterier og virus ihjel, men fjerner ikke kemikalier.</li><li><b>Tabletter</b> er billige og fylder intet. Én Aquatabs til én liter, og vent 30 minutter.</li><li><b>Filtre</b> er bedst til sø- og åvand. De fjerner bakterier, men normalt ikke virus, kemikalier eller salt. Kog vandet, hvis du er i tvivl.</li></ul>
{trevarer("aquatabs","vandpakke","befree")}
<h2>Når strømmen går, kan vandet også svigte</h2>
<p>Vandværker og pumper bruger strøm. Spar på vandet fra første færd, og fyld gryder og dunke, mens der stadig er tryk på. Husk, at spildevandet også kan være ramt. Læs også, hvordan du klarer dig med <a href="/toilet-og-hygiejne/">toilet uden vand</a>, og <a href="/tryghedspunkter/">hvor du kan hente vand</a>, hvis det varer længe.</p>''',
[K_PJECE,K_HJEM,K_BOL],
("noedmad","Vandet er på plads. Hvad så med maden?","Se, hvad der kan stå i skabet, og hvad du kan spise koldt.","Videre til nødmad","mad"),
[("Kan man drikke vandet fra varmtvandsbeholderen?","Det er ikke beregnet til at drikke. Brug det til toilet og rengøring, og gem dunkene til at drikke af."),("Må man genbruge sodavandsflasker?","Ja, hvis de er skyllet grundigt. Undgå mælke- og juicekartoner, de er svære at gøre rene."),("Holder vand på flaske evigt?","Nej. Følg datoen på flasken, og opbevar den køligt og mørkt."),("Hvad med regnvand?","Det kan bruges til toilettet. Det er ikke drikkevand uden rensning, og helst ikke fra et tag.")]))

A.append(artikel("noedmad","Udstyr og forråd","Nødmad","Nødmad til 3 døgn: indkøbsliste og frysetørret mad","Hvilken mad skal du have i skabet? Indkøbsliste til tre døgn, en menu uden komfur og fem frysetørrede løsninger regnet ud i kalorier.",
"Nødmad: Det skal stå i skabet",
"Køb mad, du alligevel kan lide. Du får en indkøbsliste, en menu uden komfur og vores syn på de frysetørrede poser.",
"mad","Glas med bønner, kikærter og asparges ved siden af en tændt lanterne",
["Vælg mad, der kan stå uden køl, og som kan spises koldt.","Supermarkedet er billigst. Frysetørret mad er lettest og holder længst.","Tjek kalorierne. Ikke alle ugepakker mætter en voksen."],
f'''<h2>Indkøbslisten til én person i tre døgn</h2>
<p>Mængderne kommer fra myndighedernes pjece. Hele listen kan købes i et almindeligt supermarked.</p>
{tabel(["Vare","Mængde","Godt at vide"],[["Knækbrød eller kiks","500 g","Holder måneder og erstatter brød"],["Havregryn","500 g","Kan spises med koldt vand eller langtidsholdbar mælk"],["Grøntsager på dåse","1,5 kg","Majs, tomater, gulerødder. Væsken er også væske"],["Bælgfrugter på dåse","300 g","Er kogt og kan spises direkte"],["Fisk på dåse","300 g","Makrel i tomat er det danske svar på feltration"],["Pasta eller couscous","500 g","Couscous skal kun trække i varmt vand"],["Nødder","100 g","Mange kalorier på lidt plads"]])}
<p>Læg olie eller pesto, tørret frugt, syltetøj, kaffe og noget sødt til. Lidt chokolade er rart at have, når det er mørkt. Og læg en <b>dåseåbner uden strøm</b> ved siden af dåserne.</p>
<h2>Tre dages menu uden komfur</h2>
{fold("Dag 1: Spis køleskabet først","<p><b>Morgen:</b> Skyr og frugt, mens det stadig er koldt.<br><b>Frokost:</b> Rugbrød med pålæg, hvis der er gået under fire timer, siden strømmen gik. Ellers makrel i tomat.<br><b>Aften:</b> Couscous udblødt i koldt vand med bønner, majs og pesto.</p><p>Letfordærvelig mad, der har stået over otte grader, skal smides ud.</p>",True)}
{fold("Dag 2: Nu er det skabets tur","<p><b>Morgen:</b> Havregryn udblødt natten over i langtidsholdbar mælk med rosiner.<br><b>Frokost:</b> Knækbrød med makrel i tomat.<br><b>Aften:</b> Kikærter, flåede tomater, olie og krydderier. Godt koldt, bedre varmt.</p>")}
{fold("Dag 3: Det nemme","<p><b>Morgen:</b> Knækbrød med peanutbutter og syltetøj.<br><b>Frokost:</b> Tun, hvide bønner og rødløg.<br><b>Aften:</b> Frysetørret gryde eller couscous med grøntsager, hvis du kan koge vand udenfor.</p>")}
<p>Kan du <a href="/madlavning-uden-stroem/">varme vand på terrassen eller altanen</a>, bliver menuen en hel del hyggeligere.</p>
<h2>Frysetørret mad: regnet efter</h2>
<p>Poserne vejer lidt og holder i årevis, men de kræver kogt vand, og det tæller med i vandregnskabet. Vi har regnet på, hvad du får pr. dag. En voksen bruger typisk omkring 2.000 kcal eller mere.</p>
{tabel(["Pakke","Pris","Pr. dag","Kcal pr. dag","Holdbarhed"],[["Food Force, 3 dage",pris("mad3"),kr(VARER["mad3"]["pris"]/3),"cirka 2.000","op til 5 år"],["Food Force, 7 dage",pris("mad7"),kr(VARER["mad7"]["pris"]/7),"cirka 1.570","op til 5 år"],["ReadyWise, 3 dage",pris("mad25"),kr(VARER["mad25"]["pris"]/3),"ikke oplyst i vores data","25 år"],["Tactical Foodpack, 7 dage",pris("tango"),kr(VARER["tango"]["pris"]/7),"ikke oplyst i vores data","se pakken"]])}
<p>Læg mærke til række to. Ugepakken er billigst pr. dag, men den giver mindre energi end tredagespakken. Køber du den, så stil nødder, knækbrød og olie ved siden af.</p>
{vare("mad3","Bedst balance mellem pris og mæthed")}
{vare("mad25","Køb én gang")}
<p>Er du i tvivl om smagen, så køb først én pose, og tag den med på tur:</p>
{vare("chili")}
<h2>Sådan undgår du madspild</h2>
<p>Lad ikke maden blive en glemt kasse i kælderen. Stil den i køkkenet, sæt nye varer bagest, og tag forfra. Så bliver forrådet udskiftet helt af sig selv. Så skal du kun købe ekstra ind den ene gang.</p>
<h2>Børn, allergi og dyr</h2>
<p>Vælg mad, børnene kender. Det er ikke nu, de skal smage kikærter for første gang. Tjek allergener på frysetørrede retter, mange indeholder mælk, hvede og soja. Og husk hundens og kattens foder, som vi har skrevet om i <a href="/boern-aeldre-og-dyr/">guiden til børn, ældre og dyr</a>.</p>''',
[K_PJECE,K_HJEM,("Produktdata: Backpackerlife.dk","https://backpackerlife.dk/")],
("madlavning-uden-stroem","Vil du have varm mad?","Se, hvilken brænder der passer til dig, og hvor du må bruge den.","Madlavning uden strøm","kogegrej"),
[("Hvilken mad holder længst?","Frysetørret mad på pose kan holde fra 5 til 25 år afhængigt af mærket. Konserves holder typisk i flere år. Tør pasta, ris og havregryn holder også længe, hvis de står tørt."),("Kan man spise dåsemad koldt?","Ja. Maden på dåse er varmebehandlet og kan spises direkte. Det gælder også bønner og kikærter."),("Hvad med brød?","Knækbrød og kiks holder. Rugbrød i tæt emballage holder et stykke tid. Mel og gær hjælper ikke meget uden ovn."),("Skal jeg købe frysetørret mad?","Nej, det er ikke nødvendigt. Det er praktisk, hvis du har lidt plads eller vil have noget, der kan stå i årevis.")]))

A.append(artikel("noedradio","Udstyr og forråd","Nødradio","Nødradio: seks modeller sammenlignet fra 149 til 699 kr.","Hvilken nødradio skal du vælge? Vi sammenligner seks radioer med håndsving og solcelle på batteri, funktioner og pris.",
"Nødradio: Hvilken skal du vælge?",
"Når nettet er væk, er det radioen, du får besked på. Den skal have FM og kunne køre uden stikkontakt. Vi har kigget på seks modeller.",
"radio","Grøn transistorradio på et bilsæde",
["FM er et krav. DR's beredskabsbeskeder sendes på P4 på FM.","Batteriets størrelse er den store forskel på billig og dyr.","Lad radioen op på forhånd. Håndsvinget er til nød, og tjek den to gange om året."],
f'''<h2>Vores valg</h2>
{vare("radio10","Den, vi ville købe til de fleste")}
<p>10.000 mAh er nok til en fuld opladning af en telefon og stadig radio bagefter. Den kan lades med USB-C, sol og håndsving, har lygte i tre trin og dansk manual. Vi har ikke haft radioerne i hænderne. Valget bygger på butikkernes oplysninger, pris og det, myndighederne anbefaler.</p>
<h2>De seks modeller side om side</h2>
{tabel(["Model","Pris","Batteri","Håndsving og sol","Det særlige"],[["DinGadget nødradio",pris("radiogadget"),"ikke oplyst","Ja, begge","Billigst. Findes i flere farver"],["Denver",pris("radiodenver"),"ikke oplyst","Ja, begge","Kendt mærke, SOS-lyd"],["PNI DYN300",pris("radiopni"),"powerbank, størrelse ikke oplyst","Solpanel, tjek håndsving","Sælges af en radioforhandler"],["Aquipe 10.000",pris("radio10"),"10.000 mAh","Ja, begge","Dansk manual"],["Aquipe 20.000",pris("radio20"),"20.000 mAh","Ja, begge","Læselys, SOS, høretelefonstik"],["FM Pro 20.000",pris("radiopro"),"20.000 mAh","Ja, begge","Mindst i forhold til batteriet"]])}
{trevarer("radiogadget","radiodenver","radio20",rek={"radiogadget":"Lavest pris","radio20":"Størst batteri for pengene"})}
<h2>Det skal du kigge efter</h2>
<h3>FM, ikke kun DAB</h3><p>DR bruger P4 på FM til beredskabsmeddelelser. En radio, der kun kan DAB, er altså ikke nok. <a href="/p4-frekvenser/">Find din lokale P4-frekvens</a>, og skriv den på et stykke tape på radioen.</p>
<h3>Håndsving: hvad giver det egentlig?</h3><p>Butikken oplyser, at tre minutters drejning på Aquipe-modellerne giver cirka et kvarters radio eller fire minutters lys. Det er fint til nyhederne hver time, men en telefon lader man ikke op på den måde.</p>
<h3>Solcellen</h3><p>Panelet på toppen er lille. Se det som vedligeholdelse i vindueskarmen og ikke som strømforsyning i december.</p>
<h3>Almindelige batterier</h3><p>Har du allerede en gammel transistorradio til AA-batterier, er den helt fin. Læg friske batterier ved siden af, ikke inde i den, så de ikke når at lække.</p>
<h2>Sådan gør du den klar på fem minutter</h2>
<ol><li>Lad den helt op med kablet.</li><li>Træk antennen ud, og find P4.</li><li>Skriv frekvensen på radioen.</li><li>Prøv håndsvinget, så alle ved, hvordan det virker.</li><li>Læg den sammen med lygterne, og sæt en påmindelse om et halvt år.</li></ol>
{tip("Du har måske en i forvejen:","Bilradioen har FM. Myndighederne nævner den også som en mulighed. Lad bare aldrig bilen køre i en lukket garage.")}
<h2>Hvad med walkie-talkier?</h2>
<p>De er gode til at holde kontakt med naboen eller børnene på korte afstande, men de erstatter ikke radioen. De kan ikke modtage nyheder fra DR. Køb radioen først.</p>''',
[K_PJECE,("Ingeniøren: Fem råd til køb af nødradio","https://ing.dk/artikel/glem-haandsving-og-solceller-erfaren-radiomand-giver-fem-raad-til-koeb-af-noedradio"),("Produktdata: Backpackerlife.dk, Kinaradio.dk og DinGadget.dk","https://backpackerlife.dk/")],
("p4-frekvenser","Find din frekvens, mens du husker det","Vælg den nærmeste by, og få frekvensen til at skrive på radioen.","Åbn P4-finderen","elmast"),
[("Hvad er den bedste nødradio?","For de fleste er en model med FM, USB-opladning, håndsving og omkring 10.000 mAh batteri det rigtige. Den koster typisk 300 til 400 kroner."),("Kan jeg bruge min mobil som radio?","Kun så længe internettet virker, for de fleste nye telefoner har ikke FM-modtager. Derfor anbefaler myndighederne en selvstændig radio."),("Er en DAB-radio god nok?","Ikke alene. Beredskabsmeddelelserne kommer på P4 på FM, så radioen skal have FM."),("Hvor længe holder en opladet nødradio strøm?","Det afhænger af batteriet, og alle batterier mister langsomt strøm på hylden. Lad den op to gange om året.")]))
