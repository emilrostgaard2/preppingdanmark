from skabelon import *
from indhold_a import K_PJECE,K_HJEM,K_BOL,K_CDC,K_CO,K_MAST,K_LUFT,K_JOD,K_MSSB,INDE
B=[]
B.append(artikel("lys-og-stroem","Udstyr og forråd","Lys og strøm","Lys og strøm i mørket: lygter, batterier og powerbanks","Hvor mange lygter, hvilke batterier og hvor stor en powerbank? Regn selv ud, hvor mange gange du kan lade telefonen op.",
"Lys og strøm, når stikkontakten er død",
"Et par timer med stearinlys er hyggeligt nok. Varer det længere, er det rart med gode lygter og strøm til telefonen.",
"lanterne","En tændt lanterne i et vindue om natten",
["En lygte til hver, der kan gå selv, og en lanterne til fællesrummet.","En powerbank på 20.000 mAh giver cirka tre fulde opladninger, ikke otte.","Vælg udstyr, der bruger samme slags batterier."],
f'''<h2>Lys: tre slags, tre opgaver</h2>
<p><b>Pandelampen</b> er den, vi ville starte med. Så har du begge hænder fri, når du skal lave mad, skifte ble eller finde hovedafbryderen. <b>Lanternen</b> lyser et rum op, så man kan spille kort. <b>Lommelygten</b> hænger i entréen og bruges til alt det andet.</p>
{trevarer("spot","orbiter","lygte",rek={"spot":"Køb den først"})}
<p>Vil du have en lygte, der aldrig har flade batterier, så findes de med håndsving. Den lyser ikke så kraftigt, men den virker altid.</p>
{vare("dynamo")}
<h3>Stearinlys</h3><p>De giver hygge og lidt lys, men under en længere afbrydelse er de også en brandfare. Stil dem stabilt, væk fra gardiner, og sluk dem, når du forlader rummet. Brug batterilys i børneværelset.</p>
<h2>Batterier: få styr på rodet</h2>
<p>Saml lygter og radio, og se, hvad de bruger. Det er næsten altid AA eller AAA. Køb én stor pakke af hver, og læg dem i en pose med tape om. Almindelige alkaliske batterier holder sig i årevis på hylden. Genopladelige er gode til hverdag, men de skal være ladet op, når det gælder.</p>
{vare("aaaaa80")}
<h2>Hvor stor en powerbank har du brug for?</h2>
<p>Du får ikke helt det, der står på æsken. Noget af strømmen går tabt undervejs, og nye telefoner har store batterier. Vi regner med, at cirka 70 procent når frem.</p>
<div class="vt"><h3>Powerbank-regneren</h3><div class="felter"><div><label for="pbmah">Powerbank</label><select id="pbmah"><option value="5000">5.000 mAh</option><option value="10000">10.000 mAh</option><option value="20000" selected>20.000 mAh</option><option value="30000">30.000 mAh</option></select></div><div><label for="pbtlf">Telefon</label><select id="pbtlf"><option value="12">Lille eller ældre telefon</option><option value="17" selected>Almindelig ny telefon</option><option value="20">Stor telefon</option></select></div></div><div class="svar" aria-live="polite">Cirka <span class="stort"><span id="pbsvar">3</span> gange</span> fra tom til fuld. Powerbanken rummer <span id="pbwh">74</span> Wh.</div></div>
{trevarer("pbbase","pbsol","pbsving",rek={"pbbase":"Mest strøm for pengene"})}
<p>Sådan rækker den længst: Slå flytilstand til, når du ikke venter besked. Skru ned for skærmen, og lad telefonen op til 80 procent ad gangen. Brug radioen til nyheder og telefonen til beskeder.</p>
<h2>Powerstation: hvornår giver det mening?</h2>
<p>En powerstation er en stor powerbank med rigtige stikkontakter. Den er dyr, og de fleste klarer sig uden. Den giver mening, hvis du har medicinsk udstyr, medicin, der skal på køl, eller arbejder hjemmefra med noget kritisk.</p>
<p>Regnestykket er enkelt: Del batteriets Wh med apparatets watt. 1.000 Wh kan i teorien trække 100 watt i ti timer. Regn med otte til ni, fordi noget går tabt undervejs. Bruger du livsvigtigt udstyr, så tal med sygehuset eller leverandøren om en plan, før du køber noget selv.</p>
<div class="trevare" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">{vare("ps200")}{vare("ps1000")}</div>
<h2>Skal man købe en generator?</h2>
<p>For de fleste er svaret nej. Den larmer, kræver brændstof, som er svært at opbevare, og den udvikler kulilte. Den må kun køre udendørs, langt fra vinduer, døre og ventilation, og aldrig i hus, garage, kælder eller på altan. Vil du koble noget til husets installation, skal det laves af en elinstallatør.</p>''',
[K_HJEM,("Bolius: Sådan virker et nødbatteri","https://www.bolius.dk/hvis-stroemmen-gaar-saadan-virker-et-noedbatteri-100177"),("Oplysninger om opladninger er vores egen beregning: mAh x 3,7 V x 70 % delt med telefonens batteri i Wh","https://preppingdanmark.dk/lys-og-stroem/")],
("stroemafbrydelse","Øv dig på den rigtige situation","Vi går en strømafbrydelse igennem time for time, så du ved, hvad du gør først.","Se forløbet","elmast"),
[("Hvor mange mAh skal en powerbank have?","10.000 mAh er nok til én person. Til et par eller en familie er 20.000 mAh et godt valg."),("Kan en powerbank ligge opladet i et år?","Den mister langsomt strøm. Lad den op hvert halve år, og opbevar den ved stuetemperatur."),("Må man tage en powerstation med på altanen og lade den med sol?","Ja, men regn med meget lav effekt om vinteren. Solceller er et supplement fra april til september."),("Hvad er bedst, stearinlys eller LED?","LED til sikkerhed og lys nok, stearinlys til stemning. LED-lygter kan stå tændt, mens man sover.")]))

B.append(artikel("madlavning-uden-stroem","Udstyr og forråd","Madlavning uden strøm","Madlavning uden strøm: gas, sprit eller stormkøkken?","Se hvilken brænder der passer til dig, hvor meget gas tre døgn kræver, og hvorfor den aldrig må bruges indendørs.",
"Varm mad uden strøm: gas, sprit eller grill?",
"Du kan godt få varm mad og kaffe, selv om komfuret er dødt. Du skal bare gøre det udenfor. Her er de nemmeste måder.",
"kogegrej","En lille brænder smelter sne i en gryde",
["Al madlavning med ild eller gas foregår udendørs.","Har du en gasgrill med en halv flaske gas, er du allerede i mål.","Et stormkøkken koster 400-600 kroner og holder i mange år."],
f'''{INDE}
<h2>Brug det, du har i forvejen</h2>
<p>Før du køber noget, så tjek terrassen. Gasgrillen kan koge vand og varme en gryde, hvis den har et sideblus, og ellers på risten. Kulgrillen kan også, den er bare langsommere. Har du et campingkomfur på loftet, så tag det ned, og se, om slangen er mør.</p>
<h2>Vælg brænder efter, hvor du bor</h2>
{tabel(["Type","Godt til","Ulempe","Pris fra"],[["Gasbrænder på dåse","Hurtig kaffe og frysetørret mad","Gassen brænder dårligere i frost",pris("gas")],["Spritkøkken","Simpelt, lydløst og uden tryk","Langsommere. Flammen er svær at se i dagslys",pris("trangia")],["Tabletkomfur","Nødplan i rygsæk eller bil","Et krus ad gangen",pris("esbit")],["Gasgrill","Familier med have","Skal have en flaske i reserve","har du måske"]])}
{vare("gas","Billigst, hvis du har en gryde")}
<p>Husk gasdåsen. Den sælges for sig, og den skal have skruegevind efter standarden EN 417 for at passe til en brænder som den her. Brug en gryde med låg, så bruger du mindre gas.</p>
{trevarer("trangia","storm9","esbit",rek={"storm9":"Til 2-4 personer"})}
<h2>Hvor meget brændsel skal du have?</h2>
<p>Skal du kun koge vand til kaffe og frysetørret mad, er det ikke meget. En dåse på 230 gram kan typisk koge et tocifret antal liter i mildt vejr, men kulde og blæst æder hurtigt af det. Vores forslag til to personer i tre døgn er én dåse i brug og én i reserve. Opbevar gas køligt, tørt og væk fra flammer, og følg anvisningen på dåsen.</p>
<h2>Sådan gør du, trin for trin</h2>
<ol><li>Stil brænderen på et fast, vandret underlag udenfor. Ikke på et plastbord.</li><li>Giv den læ, men pak den aldrig ind. Gasdåsen må ikke blive varm.</li><li>Hav et låg og et brandtæppe inden for rækkevidde.</li><li>Bruger du sprit, så fyld aldrig på en brænder, der er tændt eller stadig varm. Lad den køle helt af først.</li><li>Kog mere vand, end du skal bruge, og hæld resten på termokander.</li><li>Lad alt køle helt af, før det kommer ind.</li></ol>
{vare("brandt")}
<h2>Bor du i lejlighed?</h2>
<p>Så kan altanen være dit køkken, men tjek husordenen først. Mange foreninger har regler for gas og grill. Alternativt kan gården bruges, og det er en god grund til at aftale det med naboerne på forhånd. Det har vi skrevet mere om i guiden til <a href="/lejlighed/">beredskab i lejlighed</a>. Er der ingen mulighed, så planlæg efter <a href="/noedmad/">menuen uden komfur</a>.</p>
<h2>Brændeovn</h2>
<p>En godkendt brændeovn med skorsten må naturligvis bruges indendørs, og mange kan varme en gryde ovenpå. Sørg for, at skorstenen er fejet, og at der er en kuliltealarm i rummet.</p>
{vare("co")}''',
[K_PJECE,K_CO,K_BOL],
("varme-uden-stroem","Maden er varm. Er du?","Se, hvordan du holder et rum varmt uden at brænde noget af.","Videre til varme","varme"),
[("Må jeg bruge stormkøkken indendørs med vinduet åbent?","Nej. Kulilte kan samle sig, selv om vinduet er åbent. Brug det kun udendørs."),("Kan jeg tænde gaskomfuret i køkkenet uden strøm?","Et fast installeret gaskomfur kan ofte tændes med en tændstik, men emhætten virker ikke, og nyere komfurer kan lukke for gassen. Tjek manualen for din model."),("Hvor længe holder en gasdåse på hylden?","Gassen bliver ikke for gammel, men pakningen kan. Se efter rust og buler, og køb nye, hvis du er i tvivl.")]))

B.append(artikel("foerstehjaelp-og-medicin","Udstyr og forråd","Førstehjælp og medicin","Førstehjælp, medicin og jodtabletter i hjemmeberedskabet","Hvad skal der være i førstehjælpskassen? Syv dages fast medicin, jodtabletter til dem under 40 og de vigtige numre.",
"Førstehjælp, medicin og jodtabletter",
"Det skal du have i kassen, så du selv kan klare de små ting. Og så får du styr på reglerne for medicin og jodtabletter.",
"foerstehjaelp","En åben førstehjælpstaske med forbindinger og sårrens",
["Fast medicin: forbrug til syv døgn. Anden medicin: tre døgn.","Jodtabletter er til personer under 40 år, gravide og ammende. Tag dem kun, når myndighederne siger til.","Ring 112 ved akut livsfare. Ellers ring til din egen læge, og uden for åbningstid til lægevagten."],
f'''<h2>Det skal der være i kassen</h2>
<ul><li>Plastre i flere størrelser og sterile kompresser</li><li>Forbindinger, tape og saks</li><li>Sårrens og engangshandsker</li><li>Håndkøbsmedicin mod smerter og feber, som du plejer at bruge</li><li>Termometer og pincet</li><li>Et kort med din medicin og allergier</li></ul>
<p>De færdige sæt har det meste, men næsten aldrig medicin og termometer. Det skal du selv lægge i. Har du bil, anbefaler myndighederne en kasse mere dér.</p>
{vare("fahome","Til hjemmet")}
{trevarer("fa150","fanorth","facede",rek={"fa150":"Til bilen"})}
<h2>Fast medicin: syv døgn</h2>
<p>Det er en af de vigtige ændringer i den nye pjece. Tager du medicin hver dag, bør der altid være til en uge. Sådan gør du det uden at samle til bunke:</p>
<ol><li>Forny recepten, når der er to uger tilbage, og ikke når glasset er tomt.</li><li>Brug den ældste pakke først.</li><li>Skriv navn, styrke og dosis ned på papir. Uden strøm kan ingen slå det op for dig.</li><li>Skal medicinen på køl, så spørg apoteket, hvor længe den kan tåle stuetemperatur.</li></ol>
<p>Er du i tvivl om mængder eller opbevaring, er apoteket eller din egen læge de rigtige at spørge. Vi kan ikke rådgive om medicin.</p>
<h2>Jodtabletter: hvem, hvornår og hvorfor</h2>
<p>Sundhedsstyrelsen anbefaler, at der ligger jodtabletter hjemme, hvis nogen i hjemmet er under 40 år, gravide eller ammende. De beskytter skjoldbruskkirtlen mod radioaktivt jod efter en atomulykke. De virker ikke mod anden stråling.</p>
<ul><li>De fås i håndkøb på apoteket. Det er medicinske tabletter med 65 mg kaliumjodid, ikke kosttilskud med jod.</li><li>Tag dem <b>kun</b>, hvis myndighederne opfordrer til det, og i den dosis, de oplyser.</li><li>For personer over 40, der ikke er gravide eller ammende, vejer risikoen for bivirkninger normalt tungere end gavnen.</li><li>Det vigtigste ved en atomulykke er at blive indendørs med døre og vinduer lukket og følge med i beskederne. Gå ikke ud for at købe tabletter, hvis du har fået besked på at blive inde.</li></ul>
<p>Vi linker ikke til køb af jodtabletter. Køb dem på apoteket, og få en snak med i prisen.</p>
<h2>Numre, der skal hænge på køleskabet</h2>
{tabel(["Hvad","Nummer"],[["Akut fare for liv, brand eller forbrydelse","<b>112</b>"],["Politiet, når det ikke haster","<b>114</b>"],["Akuttelefonen, Hovedstaden","<b>1813</b>"],["Lægevagt, Sjælland","<b>1818</b>"],["Lægevagt, Syddanmark","<b>70 11 07 07</b>"],["Lægevagt, Midtjylland","<b>70 11 31 31</b>"],["Lægevagt, Nordjylland","<b>70 15 03 00</b>"]])}
<p>Du kan udfylde numrene sammen med dine egne kontakter i <a href="/kriseplan/">familiens kriseplan</a> og printe det hele på ét ark.</p>
<h2>Det bedste udstyr er et kursus</h2>
<p>Har du overvejet et førstehjælpskursus? Det tager en aften eller en dag, og du får brug for det, uanset om der kommer en krise eller ej.</p>''',
[K_PJECE,K_JOD,("Ingeniøren: Derfor skal børn have jod","https://ing.dk/artikel/soerg-have-jodtabletter-derfor-skal-boern-have-jod-mod-radioaktiv-straaling")],
("kriseplan","Saml det hele på ét ark","Udfyld numre, medicin og mødested. Det bliver kun gemt på din egen telefon eller computer.","Lav kriseplanen","varme"),
[("Hvor køber man jodtabletter?","På apoteket, i håndkøb. Spørg efter medicinske jodtabletter på 65 mg til hjemmeberedskabet."),("Skal man tage jodtabletter på forhånd?","Nej. De må kun tages, når myndighederne opfordrer til det. Unødvendig brug kan give bivirkninger."),("Hvorfor kun til dem under 40?","Skjoldbruskkirtlen er mest følsom hos unge. Med alderen falder risikoen for kræft i kirtlen, mens risikoen for bivirkninger stiger."),("Hvor længe holder en førstehjælpskasse?","Sterile varer og sårrens har en udløbsdato. Tjek dem en gang om året, og udskift det, der er for gammelt.")]))

B.append(artikel("toilet-og-hygiejne","Udstyr og forråd","Toilet og hygiejne","Toilet uden vand: sådan klarer du dig i tre døgn","Kan toilettet ikke skylle ud, er løsningen en pose, lidt papir og gode hænder. Se metoden trin for trin og hvad du skal have hjemme.",
"Når toilettet ikke kan skylle ud",
"Ja, det er lidt ulækkert at tænke på. Men det er nemt at løse med en pose og lidt papir.",
"toilet","En bunke toiletruller",
["En kraftig pose i kummen eller i en spand er nok.","Toiletpapir eller et bind i bunden suger væden.","Posen bindes og smides ud som restaffald. Aldrig i skakten."],
f'''<h2>Posemetoden, trin for trin</h2>
<ol><li>Løft brættet, og læg en kraftig affaldspose i toilettet. Slå kanten ud over kummen, og luk brættet ned over.</li><li>Læg toiletpapir, avispapir eller et bind i bunden. Det suger væsken.</li><li>Brug toilettet som normalt.</li><li>Tag posen op, pres luften ud, og bind en stram knude. Brug gerne to poser.</li><li>Smid den ud som restaffald. Bor du i etagebyggeri, så bær den ned. Den må ikke i skakten.</li><li>Vask hænder. Er der ikke vand, så brug håndsprit.</li></ol>
<p>Har du en spand med låg, virker den på samme måde. En håndfuld kattegrus ovenpå tager lugten.</p>
{tip("Kan du stadig skylle ud?","Virker afløbet, men ikke hanen, kan du hælde cirka en halv spand vand direkte i kummen. Brug regnvand eller gammelt badevand, ikke drikkevandet.")}
<h2>Det skal du have på hylden</h2>
<ul><li>Toiletpapir til en uge mere end normalt</li><li>En rulle kraftige affaldsposer</li><li>Håndsprit</li><li>Vådservietter</li><li>Bind, tamponer eller bleer efter behov</li><li>Tandbørste og tandpasta, der bliver i kassen</li></ul>
<div class="trevare" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">{vare("sprit","Skal med")}{vare("vaad","Erstatter et bad")}</div>
<h2>Vask uden vand i hanen</h2>
<p>Et par store vådservietter om dagen klarer det vigtigste: ansigt, armhuler og skridt. Vask hænder med vand og sæbe, hvis du på nogen måde kan undvære vandet, især efter toiletbesøg og før du rører mad. Ellers brug håndsprit, men det virker dårligere mod roskildesyge.</p>
<h2>Opvask</h2>
<p>Spis af gryden, eller brug paptallerkener. Tør tallerkener af med køkkenrulle med det samme, før maden sætter sig. Så kan du vente med vandet, til det er tilbage, og gemme <a href="/vand/">drikkevandet</a> til at drikke.</p>
<h2>Børn og ældre</h2>
<p>Lav metoden til en leg, og vis den, før den bliver nødvendig. Bruger nogen i hjemmet inkontinenshjælpemidler, så hav en uges forbrug liggende. Vi har samlet flere råd om <a href="/boern-aeldre-og-dyr/">børn, ældre og dyr</a>.</p>''',
[K_PJECE,K_HJEM],
("tjekliste","Kryds hygiejnen af","Punktet ligger på din liste sammen med de elleve andre.","Åbn tjeklisten","mad"),
[("Skal man købe et campingtoilet?","Nej, posemetoden er den, myndighederne viser i pjecen. Et campingtoilet er rart, hvis du har plads og alligevel bruger det på ferie."),("Må poserne komme i restaffald?","Ja, godt lukket. De må ikke i affaldsskakten."),("Kan man bruge haven?","I en nødsituation kan man grave et hul langt fra brønd og vandløb, men posen er både nemmere og renere.")]))

pk=[("pk1","1-2","Ja, 2.000 mAh","20-liters dunk, filter, tabletter","Nej","Nej","Nej"),("pk2","1-2","Ja, 10.000 mAh","20-liters dunk, filter, tabletter","50 dele","Nej","Nej"),("pk3","1-2","Ja, 20.000 mAh","20-liters dunk, filter, tabletter","Nej","Gasbrænder og gas","Nej"),("pk4","1-2","Ja, 10.000 mAh","20-liters dunk, filter, tabletter","50 dele","Stormkøkken og gas","Nej")]
selv=sum(VARER[k]["pris"] for k in ("dunk20","radio10","aquatabs","fa150"))
B.append(artikel("beredskabskasse","Udstyr og forråd","Beredskabskasser","Beredskabskasse: køb færdig eller pak den selv?","Vi har sammenlignet færdige beredskabspakker fra 399 til 1.999 kr. og regnet ud, hvad det koster at pakke kassen selv.",
"Beredskabskasse: købe den færdig eller pakke den selv?",
"En færdig kasse er nem, men der mangler næsten altid mad. Vi har set på, hvad du får for pengene.",
"vintervindue","En lampe i et mørkt rum med udsigt til sne",
["Ingen af de fire pakker med radio fra Backpackerlife indeholder mad. Den skal du lægge til.","Pakker du selv, får du præcis det, der passer til dig. Du sparer mest, hvis du allerede har noget af det.","Får du det aldrig gjort, så køb en færdig. Det er helt i orden."],
f'''<h2>Pakkerne side om side</h2>
{tabel(["Pakke","Pris","Personer","Radio","Vand","Førstehjælp","Kogegrej","Mad"],[[f"<b>{VARER[k]['navn'].replace('Beredskabspakke: ','').capitalize()}</b>",pris(k),a,b,c,d,f,g] for k,a,b,c,d,f,g in pk])}
<p>Oplysningerne er butikkens egne. Alle fire er lavet til en til to personer, så er I fire, skal du have mere vand og mad oveni.</p>
{vare("pk2","Det bedste udgangspunkt for to")}
<p>Vi peger på den, fordi den dækker radio, vand og førstehjælp, og fordi radioen kan lade en telefon op. Læg <a href="/noedmad/">tre dages mad</a> ved siden af, så er du tæt på myndighedernes liste.</p>
{vare("pk4","Mest komplet")}
{vare("pk1","Billigst")}
<h2>Kasser i fast størrelse</h2>
<p>Preplife sælger samme idé i tre størrelser. Prisen pr. person falder, jo flere I er: {kr(VARER["box1"]["pris"])} for én, {kr(VARER["box2"]["pris"]/2)} pr. person for to og {kr(VARER["box4"]["pris"]/4)} pr. person for fire. Tjek indholdet på butikkens side, før du køber, så du ikke får dobbelt af noget, du har.</p>
{trevarer("box1","box2","box4",rek={"box4":"Til familien"})}
<h2>Hvad koster det at pakke selv?</h2>
<p>En dunk, rensetabletter, en radio på 10.000 mAh og et førstehjælpssæt koster {kr(selv)} enkeltvis lige nu. Det svarer til indholdet i pakken til {pris("pk2")}, dog uden vandfilteret. Forskellen er altså lille, og her er pakken et rimeligt køb.</p>
<p>Besparelsen kommer, når du allerede har noget af det. Har du en god lygte og en førstehjælpskasse, så køb kun dunk og radio. Se rækkefølgen i <a href="/prepping-paa-budget/">prepping på budget</a>.</p>
<h2>Sådan pakker du en god kasse</h2>
<ol><li>Vælg en plastkasse med låg, som én person kan løfte.</li><li>Læg det tunge nederst og lygten øverst.</li><li>Tape en liste med indhold og datoer på indersiden af låget.</li><li>Stil den, hvor du kan finde den i mørke. Ikke bagerst på loftet.</li><li>Sæt en påmindelse i kalenderen. Du kan hente en færdig på <a href="/tjekliste/">tjeklisten</a>.</li></ol>
<h2>Med rygsæk</h2>
<p>Vil du hellere have det hele klar til at tage med, findes der en pakke i en rygsæk med radio, kogesystem, pandelampe og førstehjælp. Læs først, hvornår man faktisk har brug for en <a href="/evakueringstaske/">evakueringstaske</a>.</p>
{vare("pk5")}''',
[K_PJECE,("Produktoplysninger: Backpackerlife.dk","https://backpackerlife.dk/"),("Produktoplysninger: Preplife.dk","https://preplife.dk/")],
("noedmad","Det, kassen mangler: mad","Indkøbslisten passer i to poser fra supermarkedet.","Se madlisten","mad"),
[("Hvad skal der være i en beredskabskasse?","Vand eller dunke, mad til tre døgn, FM-radio, lygter og batterier, førstehjælp, fast medicin, hygiejneartikler, tæpper, kontanter og en liste med telefonnumre."),("Hvor skal kassen stå?","Et tørt og køligt sted, alle i hjemmet kan nå i mørke. Entréskabet er ofte bedre end kælderen."),("Hvor tit skal den tjekkes?","To gange om året er nok. Skift vandet, tjek datoer, og lad radio og powerbank op.")]))

B.append(artikel("stroemafbrydelse","Når det sker","Strømafbrydelse","Strømmen er gået: gør det her, time for time","Hvad gør du først, når strømmen går? En tidslinje fra første minut til tredje døgn og et ur til køleskab og fryser.",
"Strømmen er gået. Hvad gør du nu?",
"Start øverst, og gå nedad. Er strømmen gået lige nu, så læs kun det første afsnit, og spar på batteriet.",
"elmast","En højspændingsmast i tæt snefald om natten",
["Tjek eltavlen. Er det kun hos dig, er det din installation.","Luk køleskab og fryser, sluk apparater, og tænd radioen på P4.","Brug telefonen til beskeder, ikke til underholdning."],
f'''<h2>De første ti minutter</h2>
<ol><li><b>Se ud ad vinduet.</b> Er der lys hos naboen, så tjek eltavlen og HPFI-relæet.</li><li><b>Tag lygten frem</b>, ikke stearinlysene. Du finder dem bagefter.</li><li><b>Sluk for komfur, strygejern og andet</b>, der var tændt. Lad en enkelt lampe stå på "on", så du kan se, når strømmen kommer tilbage.</li><li><b>Hold køleskab og fryser lukket.</b></li><li><b>Tænd radioen på P4.</b> Kender du ikke frekvensen, så <a href="/p4-frekvenser/">slå den op nu</a>, mens telefonen har strøm.</li></ol>
{farlig("Ring kun 112, hvis nogen er i fare","Strømafbrydelser meldes til dit netselskab, ikke til 112. Hold dig fra nedfaldne ledninger, og ring 112, hvis de er til fare for nogen.")}
<h2>Uret til køleskab og fryser</h2>
<p>Skriv, hvornår strømmen gik, så regner vi ud, hvornår du skal tage stilling til maden.</p>
<div class="vt" id="kur"><label for="kurt">Strømmen gik</label><input type="datetime-local" id="kurt"><div class="svar"><dl class="stat" style="grid-template-columns:1fr 1fr;min-height:0"><dt>Køleskab, tjek maden</dt><dd id="kur4">-</dd><dt>Halvfuld fryser, tjek</dt><dd id="kur24">-</dd><dt>Fuld fryser, tjek</dt><dd id="kur48">-</dd></dl><p class="note">Gælder, hvis dørene har været lukket hele tiden. Tiderne bygger på amerikanske CDC: cirka 4 timer i køleskabet og 24 til 48 timer i fryseren.</p></div></div>
<p>Har du et termometer, er det bedre end uret. Bolius skriver, at maden i køleskabet skal kasseres, hvis temperaturen kommer over otte grader, og frysevarer, når de kommer over nul. Smag aldrig på maden for at afgøre det.</p>
<h2>Efter et par timer</h2>
<p>Wifi er væk, for routeren har ikke strøm. Mobilnettet kan holde længere, men ikke nødvendigvis. En del master har intet batteri, og andre kører kun de første timer. Send derfor de vigtige beskeder tidligt, og brug sms. Den når ofte igennem, når et opkald ikke kan.</p>
<p>Spar også på vandet. Pumper på vandværk og rensningsanlæg bruger strøm. Fyld dunke og gryder, mens der er tryk på.</p>
{vare("radio10","Gør dig uafhængige af mobilnettet")}
<h2>Den første nat</h2>
<ul><li>Saml alle i ét rum, og luk dørene til resten. Se, hvordan du <a href="/varme-uden-stroem/">holder på varmen</a>.</li><li>Sluk alle stearinlys, før du sover.</li><li>Stil en lygte ved toilettet.</li><li>Bank på hos naboen, hvis det er en, der bor alene.</li></ul>
<h2>Andet døgn</h2>
<p>Nu er det skabets tur. Spis efter <a href="/noedmad/">menuen uden komfur</a>, eller <a href="/madlavning-uden-stroem/">kog vand udenfor</a>. Lad telefonen op fra powerbanken, og lyt til nyhederne på faste tidspunkter i stedet for hele tiden. Så holder batterierne længere.</p>
<h2>Tredje døgn og længere</h2>
<p>De fleste afbrydelser i Danmark er slut for længst. Trækker det ud, så hør efter i radioen, om kommunen har åbnet steder, hvor du kan få varme, vand eller strøm. Se listen over <a href="/tryghedspunkter/">steder i din kommune</a>. Og brug naboerne: Måske har én brænde, en anden en gasgrill, og du har radioen.</p>
<h2>Når lyset kommer tilbage</h2>
<ol><li>Tænd apparaterne ét ad gangen.</li><li>Gennemgå køleskab og fryser. Er du i tvivl, så smid det ud.</li><li>Lad vandet løbe lidt, før du drikker det, og følg vandværkets råd.</li><li>Fyld op igen: vand, batterier, powerbank.</li><li>Skriv ned, hvad du manglede, mens du husker det, og sæt det på <a href="/tjekliste/">listen</a>.</li></ol>''',
[K_BOL,K_CDC,K_MAST,K_PJECE],
("beredskabstest","Hvor længe ville du have klaret dig?","Tag testen nu, mens du tænker på det. Den tager et minut.","Tag testen","nat-hus"),
[("Hvor længe holder maden i køleskabet uden strøm?","Cirka fire timer, hvis døren holdes lukket. Kommer temperaturen over otte grader, skal letfordærvelig mad smides ud."),("Hvor længe holder fryseren uden strøm?","En fuld fryser holder typisk kulden i op til 48 timer og en halvfuld i cirka 24 timer, hvis den ikke bliver åbnet."),("Virker mobilen under en strømafbrydelse?","Måske de første timer. Nogle mobilmaster har batteri, andre har ikke. Regn ikke med den, og hav en FM-radio."),("Virker toilettet uden strøm?","Ofte et stykke tid, men vandtryk og kloakpumper kan svigte. Skyl mindre, og hav poser klar.")]))

SIG='''<div class="vt"><h3>Lær signalerne at kende</h3><p class="note" style="margin-bottom:1rem">Tryk for at se mønstret og høre en blød prøvetone på fem sekunder. Det er kun en øvelse, ikke den rigtige sirene. De rigtige signaler varer 45 sekunder.</p><div class="sirene">
<button type="button" data-sig="stig" aria-pressed="false"><svg viewBox="0 0 200 70" preserveAspectRatio="none" aria-hidden="true"><path d="M4 62 12 12 50 62 58 12 98 62 106 12 146 62 154 12 196 62" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/></svg><b>Gå indenfor</b><span>Stiger hurtigt og falder langsomt, fire gange. Gå ind, luk vinduer, hør DR eller TV 2.</span></button>
<button type="button" data-sig="fald" aria-pressed="false"><svg viewBox="0 0 200 70" preserveAspectRatio="none" aria-hidden="true"><path d="M4 12 24 60V12L46 60V12L68 60V12L90 60V12L112 60V12L134 60V12L156 60V12L178 60V12L196 60" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/></svg><b>Luftalarm (ny)</b><span>Korte, hurtigt faldende toner. Søg dækning med det samme.</span></button>
<button type="button" data-sig="lang" aria-pressed="false"><svg viewBox="0 0 200 70" preserveAspectRatio="none" aria-hidden="true"><path d="M4 36H196" fill="none" stroke="currentColor" stroke-width="5"/></svg><b>Faren er forbi</b><span>Én lang, jævn tone. Den akutte fare er ovre.</span></button></div></div>'''
B.append(artikel("luftalarm","Når det sker","Sirener og luftalarm","Luftalarm og sirener: sådan lyder de, og det gør du","Danmark har fået et nyt signal for luftalarm. Lær forskel på de tre sirener, og se hvor du søger dækning inde, ude og i bilen.",
"Sirener og luftalarm: De tre signaler",
"Fra 30. november 2026 har Danmark et nyt varsel. Det tager to minutter at lære forskellen.",
"koebenhavn","En plads i København i skumringen med gadelygter tændt",
["Tone, der stiger hurtigt og falder langsomt, fire gange: Gå indenfor, og hør nyhederne.","Korte, hurtigt faldende toner: Luftalarm. Søg dækning straks.","Én lang tone: Faren er forbi."],
SIG+f'''<h2>Når luftalarmen lyder</h2>
<h3>Er du inde</h3><ul><li>Gå ind mod midten af bygningen, og hold dig fra vinduer, glas og yderdøre.</li><li>Få så mange vægge som muligt mellem dig og det fri, helst to.</li><li>En kælder uden vinduer og med flere udgange er et godt sted.</li><li>Er der intet rum uden vinduer, så læg dig under et solidt bord eller bag et møbel, der kan stoppe glas og splinter.</li><li>Bliv, til alarmen er afblæst.</li></ul>
<h3>Er du ude</h3><ul><li>Gå indenfor, hvis du kan nå det inden for få minutter.</li><li>Ellers væk fra biler, vinduer og ting, der kan brænde. Find en solid mur eller en grøft, læg dig ned, og beskyt hovedet.</li></ul>
<h3>Kører du bil</h3><ul><li>Undgå hårde opbremsninger. Kør roligt ind til siden, så udrykningskøretøjer kan komme forbi, forlad bilen, og søg dækning.</li></ul>
<h3>Er du i bus, tog eller metro</h3><ul><li>Stig af ved næste stop, og søg dækning. Træk ikke i nødbremsen. I metroen følger du personalet og højttalerne. Metroen er ikke et tilflugtssted.</li></ul>
<h2>S!RENEN på mobilen</h2>
<p>Sirenerne på tagene følges af en besked på telefonen, hvis du er i området. Den fortæller, hvad der sker, hvor det sker, og hvad du skal gøre. Ved luftalarm står der, at du straks skal søge dækning. Senere kommer en ny besked, når faren er ovre.</p>
<p>Beskeden kræver, at mobilnettet virker. Derfor er radioen stadig vigtig. Find din <a href="/p4-frekvenser/">P4-frekvens</a>, mens der er ro på.</p>
<h2>Er børnene i skole?</h2>
<p>Så skal du ikke hente dem. Personalet tager dem i sikkerhed, og du bringer både dig selv og andre i fare ved at køre afsted. Fortæl børnene det på forhånd, så de ved, at de voksne på skolen har ansvaret, og at du kommer, når det er sikkert. Flere råd står i <a href="/boern-aeldre-og-dyr/">guiden til familier</a>.</p>
<h2>Hvad med beskyttelsesrum?</h2>
<p>De offentlige beskyttelsesrum er ikke klargjort og indgår ikke i rådene lige nu. Brug tiden på at finde det bedste sted i din egen bolig: gangen, badeværelset uden vindue eller kælderen. Prøv det en enkelt gang sammen, så alle ved, hvor I går hen.</p>
{tip("En øvelse på to minutter:","Gå gennem boligen, og stil dig dér, hvor der er to vægge mellem dig og gaden. Det er dit sted.")}
<h2>Ser du en drone?</h2>
<p>Den er sandsynligvis lovlig. Er du utryg, så gå væk, og ring 114. Er en drone styrtet ned, så hold mindst 150 meters afstand, ring 112, advar andre, og lad være med at dele billeder.</p>''',
[K_LUFT,K_PJECE,K_MSSB],
("kriseplan","Aftal det, før det sker","Hvor går du hen, hvem ringer til hvem, og hvad gør børnene? Skriv det ned på fem minutter.","Lav kriseplanen","boernevaerelse"),
[("Hvordan lyder den nye luftalarm?","Som en serie hurtigt faldende toner. Hver tone varer omkring et sekund, og serien varer 45 sekunder og kan blive gentaget."),("Hvad er forskellen på de to alarmer?","Den kendte sirene stiger hurtigt og falder langsomt, fire gange i træk. Den betyder gå indenfor og søg information. Luftalarmen er en serie korte, hurtigt faldende toner og betyder søg dækning straks."),("Skal jeg ringe 112, når sirenen lyder?","Nej. Ring kun 112, hvis der er akut brug for hjælp. Linjerne skal være fri."),("Kan man slå S!RENEN fra?","Lad den være slået til. Den bliver brugt ved alvorlig fare i dit område og ved varslede tests.")],reklame=False))

B.append(artikel("varme-uden-stroem","Når det sker","Varme uden strøm","Hold varmen uden strøm: ét rum, tre lag og ingen kulilte","Fjernvarmepumpen står stille og radiatorerne bliver kolde. Sådan holder du ét rum varmt og undgår kulilte og brand.",
"Hold varmen uden strøm",
"Du kan ikke varme hele huset op uden strøm. Men du kan sagtens holde ét rum lunt, og så klarer I den.",
"varme","Foldede uldtæpper i en stabel",
["Saml alle i ét rum, og luk dørene til resten.","Klæd dig på i lag, før du begynder at fryse.","Brænd aldrig gas, grill eller sprit af indendørs."],
f'''<h2>Derfor bliver der koldt, selv om du har fjernvarme</h2>
<p>De fleste anlæg har en pumpe eller styring, der bruger strøm. Det gælder fjernvarme, gasfyr, pillefyr og naturligvis varmepumper. Et velisoleret hus holder længe på varmen, et ældre mærker det samme nat.</p>
<h2>Saml jer i ét rum</h2>
<ol><li>Vælg det mindste rum, alle kan sove i. Gerne mod syd og uden mange vinduer.</li><li>Luk dørene, og læg et tæppe foran sprækken.</li><li>Træk gardinerne for, når det bliver mørkt, og fra, når solen skinner.</li><li>Læg tæpper på gulvet. Kulden kommer nedefra.</li><li>Byg en hule af bord og dyner til børnene. Den er faktisk varmere indeni.</li><li>Luft ud et par minutter, så fugten kommer ud.</li></ol>
<h2>Tag tøj på i lag</h2>
<p>Tre tynde lag varmer bedre end ét tykt. Inderst noget, der holder fugten væk, for eksempel uld. Derefter en trøje og yderst noget vindtæt. Hue og tørre sokker gør en større forskel end endnu en sweater.</p>
<div class="trevare" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">{vare("ulddame")}{vare("uldherre")}</div>
<h2>Tæppe, dyne eller sovepose?</h2>
<p>Har du gode dyner, så brug dem, og læg et uldtæppe ovenpå. Soveposen er god til den, der altid fryser, og til gæster på gulvet. Nødsoveposen i folie er til bilen og den yderste nødplan. Den knitrer lidt, men den virker.</p>
{vare("uldtaeppe","Til hele husstanden")}
{trevarer("sovepose","noedsove","orbiter",rek={"noedsove":"En i bilen"})}
<h2>Varme indefra</h2>
<p>Spis noget fedt, før du går i seng, og drik noget varmt. Har du <a href="/madlavning-uden-stroem/">kogt vand udenfor</a>, så hæld det på en varmedunk eller en drikkedunk med tæt låg, og læg den i fodenden med en sok om.</p>
{INDE}
<h2>Må man bruge en gasovn?</h2>
<p>Vi fraråder det. Myndighedernes råd er aldrig at bruge apparater, der udvikler røg eller kulilte, indendørs. Har du allerede en gasovn, der er godkendt til indendørs brug, så følg anvisningen nøje, luft ud, og hav en kuliltealarm. Udstyr til terrasse og telt må aldrig bruges inde.</p>
{vare("co","Skal op, hvis du fyrer med noget")}
<h2>Hold øje med dem, der fryser hurtigst</h2>
<p>Små børn og ældre mister varmen hurtigere og siger det ikke altid selv. Ryster en person voldsomt, bliver sløv eller taler utydeligt, kan det være nedkøling. Ring 112, og varm personen op langsomt med tæpper.</p>
<h2>Frostsikring</h2>
<p>Er det hård frost, og er huset koldt i flere døgn, kan vandrør fryse. Lad en hane dryppe, hvis vandet virker, og find ud af på forhånd, hvor hovedhanen sidder.</p>''',
[K_PJECE,K_BOL,K_CO],
("boern-aeldre-og-dyr","Er der nogen, du skal passe ekstra på?","Børn, ældre og dyr har brug for lidt mere end standardlisten.","Læs guiden","hund"),
[("Hvor koldt må der være i et rum, man sover i?","Raske voksne kan sove i et køligt rum med gode dyner. Spædbørn, ældre og syge bør ikke ligge i kulde. Søg hen til familie eller naboer, hvis du ikke kan holde dem varme."),("Varmer stearinlys et rum op?","Kun en smule. Et lys giver langt mindre varme end en radiator, og mange lys giver brandfare og dårlig luft."),("Virker brændeovnen uden strøm?","Ja, almindelige brændeovne gør. Pilleovne og ovne med blæser har brug for strøm.")]))

B.append(artikel("kontanter-og-betaling","Når det sker","Betaling under nedbrud","Betaling under nedbrud: kort, kontanter og pinkode","Hav to kort af forskellige mærker, kend pinkoden og læg cirka 250 kr. pr. person i små sedler. Se hvorfor, og hvor pengene skal ligge.",
"Når kortet ikke virker",
"Vi betaler næsten alt med kort og telefon. Derfor er det smart at have lidt kontanter og et ekstra kort, hvis systemet går ned.",
"stormfald","Et væltet træ spærrer en vej efter isslag",
["Cirka 250 kroner pr. person i mønter og små sedler.","To fysiske kort af forskellige mærker, for eksempel Dankort og Mastercard.","Kend pinkoden. Uden net virker telefon og kontaktløs betaling ikke altid."],
f'''<h2>Derfor tre slags penge</h2>
<p>Nedbrud rammer sjældent det hele på én gang. Er det ene kortnet nede, virker det andet måske. Er nettet væk, kan nogle butikker stadig tage imod kort offline, men så kræver det som regel chip og pinkode. Og er alt nede, er der kontanter. Derfor er rådet at have alle tre muligheder: to kort, en betalingsapp og lidt penge i skuffen.</p>
<h2>Hvor meget, og i hvad?</h2>
<p>Myndighedernes tal er cirka 250 kroner pr. person. Til en familie på fire er det 1.000 kroner. Få dem i halvtredsere, hundredekronesedler og mønter. Butikken kan ikke nødvendigvis give tilbage på en femhundredkroneseddel.</p>
{tabel(["Husstand","Beløb","Forslag"],[["1 person","250 kr.","1 x 100, 2 x 50, 50 kr. i mønter"],["2 personer","500 kr.","2 x 100, 4 x 50, 100 kr. i mønter"],["4 personer","1.000 kr.","5 x 100, 7 x 50, 150 kr. i mønter"]])}
<h2>Hvor skal de ligge?</h2>
<p>Et sted, du kan finde i mørke, og som ikke er det første, en tyv kigger. Læg dem ikke i beredskabskassen i kælderen, hvis den ikke er låst. Skriv ikke pinkoder på kortet. Lær dem i stedet, og brug chip og pin en gang om måneden, så fingrene husker dem.</p>
<h2>Papirer, der er gode at have på papir</h2>
<ul><li>Kopi af pas eller kørekort</li><li>Forsikringsselskab og policenummer</li><li>Medicinliste</li><li>Telefonnumre til familie, skole og arbejde</li></ul>
<p>Det sidste klarer <a href="/kriseplan/">kriseplanen</a> for dig. Læg papirerne i en plastlomme, så kan de også hurtigt komme i <a href="/evakueringstaske/">tasken</a>, hvis du skal afsted.</p>
<h2>Tænk også på tanken</h2>
<p>Benzinpumper og ladestandere bruger både strøm og betaling. En god vane er at fylde op, når tanken er halv, især når der er varslet storm.</p>''',
[K_HJEM,K_PJECE],
("tjekliste","To minutter, så er punktet klaret","Læg pengene i skuffen, og kryds betalingen af.","Åbn tjeklisten","sylteglas"),
[("Er 250 kroner nok?","Det er myndighedernes vejledende beløb pr. person. Har du fyldt skabet i forvejen, rækker det længere."),("Virker MobilePay under et nedbrud?","Kun hvis både mobilnet, app og bank virker. Hav derfor også kort og kontanter."),("Skal jeg hæve alle mine penge?","Nej. Rådet er et mindre beløb. Pengene er sikrere i banken.")],reklame=False))

B.append(artikel("evakueringstaske","Når det sker","Evakueringstaske","Evakueringstaske: pakkeliste til når du skal hurtigt afsted","De fleste kriser klares bedst hjemme. Men ved brand, oversvømmelse eller gasudslip skal du kunne gå på fem minutter. Her er pakkelisten.",
"Evakueringstasken: klar på fem minutter",
"I Danmark er rådet næsten altid at blive hjemme. Tasken her er til undtagelsen: branden i opgangen, stormfloden eller gasudslippet i kvarteret.",
"rygsaek","En sort rygsæk på et trægulv",
["Bliv hjemme, medmindre myndighederne eller en akut fare siger noget andet.","Én taske pr. person, som personen selv kan bære.","Medicin, papirer, oplader og tøj kommer først."],
f'''<h2>Hvornår er det relevant?</h2>
<p>På amerikansk hedder den <i>bug out bag</i> og er pakket til vildmarken. Sådan er det sjældent i Danmark. Her er det mere sandsynligt, at du skal sove to nætter hos familien, fordi kælderen står under vand. Pak til det.</p>
<h2>Pakkelisten</h2>
{fold("Altid med","<ul><li>Fast medicin og medicinliste</li><li>Pas eller kørekort, kopi af forsikring</li><li>Kontanter, kort og nøgler</li><li>Telefon, kabel og powerbank</li><li>Vand, en halv til en hel liter, og noget at spise</li></ul>",True)}
{fold("Tøj og søvn","<ul><li>Undertøj og sokker til to dage</li><li>Varm trøje, regnjakke og hue</li><li>Ørepropper og et tyndt tæppe</li></ul>")}
{fold("Praktisk","<ul><li>Pandelampe og radio</li><li>Håndsprit, tandbørste, bind eller bleer</li><li>Lille førstehjælpssæt</li><li>Papir og blyant</li></ul>")}
{fold("Til børn og dyr","<ul><li>Bamsen. Den må du ikke glemme.</li><li>Snacks og et kortspil</li><li>Snor, transportkasse og foder til dyret</li><li>Seddel med navn og telefonnummer i barnets lomme</li></ul>")}
<h2>Vælg en taske, du ejer</h2>
<p>En almindelig rygsæk er fin. Den skal kunne bæres på ryggen, så hænderne er fri til børn og gelænder. Skal du alligevel købe en, er 40 til 55 liter passende til en voksen.</p>
{vare("rygsaek")}
<h2>Små ting, der vejer lidt og hjælper meget</h2>
{trevarer("spot","multitool","taend")}
<h2>Inden du går ud ad døren</h2>
<ol><li>Er det brand, så gå nu. Lad tasken stå, hvis den ikke er inden for rækkevidde.</li><li>Sluk for komfur og levende lys, hvis det er sikkert.</li><li>Tag varmt fodtøj på.</li><li>Læg en besked om, hvor du er taget hen.</li><li>Gå til dit aftalte mødested. Har du ikke et, så aftal det i aften, og skriv det i <a href="/kriseplan/">kriseplanen</a>.</li></ol>
<p>Ved giftig røg gælder det modsatte: Gå indenfor, luk vinduer og ventilation, og <a href="/luftalarm/">følg med i beskederne</a>.</p>''',
[K_PJECE,("Borger.dk: Varsling ved ulykker og katastrofer","https://www.borger.dk/politi-retsvaesen-forsvar/Forsvar-og-beredskab/varsling-ved-ulykker-og-katastrofer")],
("kriseplan","Hvor mødes I?","To mødesteder og fem numre. Det er hele planen, og den kan hænge på køleskabet i aften.","Lav planen","lejlighed"),
[("Skal alle danskere have en evakueringstaske?","Nej, den står ikke på myndighedernes liste. Få styr på hjemmet først, og pak tasken bagefter, hvis du har lyst eller bor udsat."),("Hvor tung må den være?","En tommelfingerregel er, at den ikke bør veje mere end en femtedel af kropsvægten, og gerne mindre.")]))

B.append(artikel("boern-aeldre-og-dyr","Kom i gang","Børn, ældre og dyr","Beredskab med børn, ældre og dyr: det, listerne glemmer","Sådan taler du med børn om kriser uden at skræmme dem, hjælper ældre i familien og husker hund og kat.",
"Børn, ældre og dyr",
"De normale lister er lavet til raske voksne. Har du børn, ældre eller dyr i familien, skal der lidt ekstra til.",
"boernevaerelse","Et børneværelse med en lysende globus ved sengen",
["Giv børn en opgave. Det er lettere at være modig, når man har ansvaret for lygten.","Lav en aftale med den ældre i familien, før der er brug for den.","Hunden skal have både vand, foder og sin medicin."],
f'''<h2>Små børn</h2>
<p>Regn med samme mængde vand som til en voksen. Får barnet modermælkserstatning, så hav pulver og sutteflasker til tre døgn ekstra. Vand, der har stået på dunk, bør koges først, især til de mindste. Planlæg derfor, hvordan du koger vand uden strøm, eller hav drikkeklar erstatning. Spørg sundhedsplejersken, hvis du er i tvivl. Bleer, cremer og vådservietter er det, man løber tør for først.</p>
<ul><li>Læg en natlampe med batteri på børneværelset. Ikke stearinlys.</li><li>Pak et spil, en bog og noget at tegne med i kassen.</li><li>Gem lidt af det slik, de bedst kan lide.</li></ul>
<h2>Sådan taler du med børn om det</h2>
<p>Børn opdager det alligevel, hvis der er noget. Så sig det kort og roligt: "Nogle gange går strømmen. Så har vi lygter, mad og en radio, og vi sover alle sammen i stuen." Hold det konkret, og undgå nyhedsbilleder.</p>
{fold("Sætninger, der virker","<p>\"Det er ikke noget, vi tror, der sker i dag. Det er ligesom cykelhjelmen.\"<br>\"Der er mange voksne, hvis job det er at passe på os.\"<br>\"Hvis du er i skole, når sirenen lyder, så følger du din lærer. Vi kommer, når det er sikkert.\"</p>",True)}
{fold("En øvelse, børn elsker","<p>Hold en aften uden strøm. Sluk for lyset klokken 18, spis kold mad ved stearinlys, find P4 på radioen, og sov i stuen. Du opdager selv, hvad der mangler, og børnene husker det som en fest.</p>")}
<h2>Ældre i familien</h2>
<p>Ring, og spørg på en god dag. Mange siger, at de klarer sig, så stil hellere konkrete spørgsmål:</p>
<ul><li>Har du medicin til en uge?</li><li>Hvor er lygten, og virker den?</li><li>Kan du selv løfte en dunk? Ellers er to små bedre.</li><li>Hvem har nøgle hos dig?</li><li>Hvad gør vi, hvis telefonen er død?</li></ul>
<p>Får man vigtig hjælp fra kommunen eller regionen, har de ansvaret for at planlægge, hvordan den fortsætter i en krise. Spørg hjemmeplejen, hvad planen er. En radio med få knapper og en stor lanterne er en god gave.</p>
<div class="trevare" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">{vare("radiodenver","En god gave")}{vare("orbiter","Lyser hele stuen op")}</div>
<h2>Sygdom, handicap og hjælpemidler</h2>
<p>Bruger nogen udstyr, der kræver strøm, for eksempel iltapparat, elkørestol eller seng, så aftal en plan med leverandøren eller afdelingen nu. Skriv ned, hvad der skal bruges, hvor længe batteriet holder, og hvem du ringer til.</p>
<h2>Hund, kat og andre dyr</h2>
{foto("hund","En mops pakket ind i et tæppe","(max-width:980px) 100vw, 740px")}
<p style="margin-top:1rem">Dyr skal med i regnskabet fra start. Læg tre dages foder og den medicin, de får, i samme kasse som din egen mad. En hund på 25 kilo drikker omkring halvanden liter om dagen, en kat cirka en kvart liter. <a href="/beregner/">Beregneren</a> lægger det til.</p>
<ul><li>Kat: ekstra grus og en bakke, hvis den ellers er udekat.</li><li>Hund: snor på, når der er sirener eller uro. Mange stikker af.</li><li>Mærkning: Tjek, at telefonnummeret i registret er rigtigt.</li></ul>''',
[K_PJECE,("Kriseinformation.dk: Tal med børn om kriser","https://kriseinformation.dk/hvad-kan-du-goere-inden-en-krise/tal-med-boern-om-kriser/"),("Kriseinformation.dk: Hvis du har behov for ekstra støtte","https://kriseinformation.dk/hvad-kan-du-goere-inden-en-krise/hvis-du-har-behov-for-ekstra-stoette/"),("Ældre Sagen: Forbered dig og dine nærmeste på krisetider","https://www.aeldresagen.dk/viden-og-raadgivning/hverdagsliv/bolig/bolig-og-planlaegning/forbered-dig-og-dine-naermeste-paa-krisetider")],
("kriseplan","Skriv aftalen ned sammen","Hvem henter, hvem ringer, og hvor mødes I? Udfyld den med børnene ved bordet.","Lav familiens plan","boernevaerelse"),
[("Skal jeg hente mit barn i skole under en luftalarm?","Nej. Personalet hjælper børnene i sikkerhed. Vent, til alarmen er afblæst."),("Må børn få jodtabletter?","De er i målgruppen, men kun når myndighederne opfordrer til det og i den dosis, der bliver oplyst. Læs mere i guiden til førstehjælp og medicin."),("Hvor meget vand skal en baby have med i regnskabet?","Regn med tre liter i døgnet som for alle andre. Det dækker også blanding af mad.")]))

B.append(artikel("lejlighed","Kom i gang","Beredskab i lejlighed","Beredskab i lejlighed: tre døgn på få kvadratmeter","Bor du på tredje sal uden kælder og altan? Sådan finder du plads til vand og mad, og det skal du aftale med naboerne.",
"Beredskab i lejlighed",
"Der er ikke meget plads, men det kan sagtens lade sig gøre. Og så har du naboer lige ved siden af, der kan hjælpe.",
"lejlighed","Etageejendomme i røde mursten ved havnen",
["Del vandet op i små dunke, og fordel det i boligen.","Vandtrykket forsvinder ofte først på de øverste etager.","Én fælles grill i gården er nok til hele opgangen."],
f'''<h2>Her kan du gemme det væk</h2>
<p>Forråd til to personer i tre døgn fylder mindre end en kuffert. Prøv de her steder:</p>
<ul><li><b>Under sengen:</b> en flad kasse med mad og batterier.</li><li><b>Bagerst i garderobeskabet:</b> to dunke à ti liter på gulvet.</li><li><b>Over køleskabet:</b> lygte, radio og powerbank i en kurv.</li><li><b>Sokkelskuffen i køkkenet:</b> konserves i ét lag.</li></ul>
{vare("dunk10","Til at bære op ad trapper")}
<h2>Vand på fjerde sal</h2>
<p>Mange ejendomme har en pumpe, der hæver trykket. Uden strøm kan hanerne på de øverste etager blive tørre, mens naboen i stuen stadig har vand. Hav derfor det meste stående fyldt, og brug kun den foldbare dunk som supplement. Alt om mængder og opbevaring står i <a href="/vand/">vandguiden</a>.</p>
<h2>Uden elevator og dørtelefon</h2>
<p>Elevator, dørtelefon, trappelys og elektriske låse bruger strøm. Hav en lygte ved døren, find ud af, om hoveddøren kan låses op manuelt, og aftal, hvem der hjælper den, der ikke kan gå på trapper.</p>
<h2>Mad og varme</h2>
<p>Planlæg efter kold mad. <a href="/noedmad/">Menuen uden komfur</a> er lavet til netop dig. Vil du have noget varmt, så må det foregå udendørs. Tjek husordenen for altangrill og gas, før du køber en brænder.</p>
{INDE}
<p>Til gengæld holder en lejlighed længe på varmen, når der er naboer på alle sider. Vælg det inderste rum, og <a href="/varme-uden-stroem/">gør det til fælles soverum</a>.</p>
<h2>Få opgangen med</h2>
<p>Det er meget nemmere, når I er flere om det. Foreslå det til næste generalforsamling, eller hæng en seddel op. Fem punkter er nok:</p>
<ol><li>Hvem har brug for hjælp, og hvem har nøgle?</li><li>Hvor hænger beskeder, når gruppen på Facebook er væk?</li><li>Hvem har radio, grill, værktøj eller førstehjælpskursus?</li><li>Hvor er hovedhane, eltavle og kælderrum?</li><li>Hvor gør vi af affald og toiletposer?</li></ol>
{tip("Seddel til opgangen:","\"Hej naboer. Skal vi bruge ti minutter på at aftale, hvem der gør hvad, hvis strømmen går? Jeg giver kaffe torsdag kl. 19.\"")}
<h2>Toilettet</h2>
<p>I etagebyggeri kan afløbet stoppe, hvis kloakpumpen står stille, og så kommer det op i stueetagen. Stop med at skylle ud, hvis du får besked om det, og brug <a href="/toilet-og-hygiejne/">posemetoden</a>.</p>''',
[K_PJECE,("Idékatalog til boligforeninger (pdf)","https://www.frivilligcentret.dk/images/nyheder/Kriseparat%20i%20foreningen/Kriseparat%20idekatalog%20til%20boligforeninger%20.pdf")],
("tjekliste","Passer det hele i ét skab?","Ja. Gå listen igennem, og kryds af undervejs.","Åbn tjeklisten","mad"),
[("Må jeg have gasflaske i lejligheden?","Der er regler for mængde og opbevaring, og mange foreninger har egne forbud. Spørg ejendommens administration, før du køber."),("Hvor meget vand kan gulvet bære?","To dunke à 20 liter vejer som et barn på ti år og er uden problemer. Fordel større mængder langs væggene."),("Hvad gør vi, hvis vi slet ikke har plads?","Begynd med seks flasker vand, en radio, en lygte og mad til to dage bagerst i skabet. Det er langt bedre end ingenting.")]))
ALLE_B=B
