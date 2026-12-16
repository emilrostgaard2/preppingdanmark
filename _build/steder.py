# Steder, kommunerne selv (eller pressen) har offentliggjort. Ret her, når en ny kommune melder ud.
TJEKKET = "2026-12-16"
KOMMUNER = """Aabenraa Aalborg Aarhus Albertslund Allerød Assens Ballerup Billund Bornholm Brøndby Brønderslev Dragør Egedal Esbjerg Fanø Favrskov Faxe Fredensborg Fredericia Frederiksberg Frederikshavn Frederikssund Furesø Faaborg-Midtfyn Gentofte Gladsaxe Glostrup Greve Gribskov Guldborgsund Haderslev Halsnæs Hedensted Helsingør Herlev Herning Hillerød Hjørring Holbæk Holstebro Horsens Hvidovre Høje-Taastrup Hørsholm Ikast-Brande Ishøj Jammerbugt Kalundborg Kerteminde Kolding København Køge Langeland Lejre Lemvig Lolland Lyngby-Taarbæk Læsø Mariagerfjord Middelfart Morsø Norddjurs Nordfyn Nyborg Næstved Odder Odense Odsherred Randers Rebild Ringkøbing-Skjern Ringsted Roskilde Rudersdal Rødovre Samsø Silkeborg Skanderborg Skive Slagelse Solrød Sorø Stevns Struer Svendborg Syddjurs Sønderborg Thisted Tønder Tårnby Vallensbæk Varde Vejen Vejle Vesthimmerland Viborg Vordingborg Ærø""".split()
assert len(KOMMUNER) == 98, len(KOMMUNER)
def _l(t): return [tuple(x.split("|")) for x in t.strip().split("\n")]
# kommune: (status, overskrift, tekst, steder, kildenavn, kildelink)   status: klar / undervejs
STEDER = {
"Assens": ("klar","6 bemandede informationspunkter","Her kan du få lokal information, hvis kommunens hjemmeside, Facebook og telefon er nede i flere dage.", _l("""Borgerservice, Assens Rådhus|Rådhus Allé 5, Assens
Glamsbjerg Bibliotek|Søndergade 3A, Glamsbjerg
Haarby Bibliotek|Skolevej 10, Haarby
Tommerup Bibliotek|Tallerupvej 85, Tommerup
Vissenbjerg Bibliotek|Vestergade 2, Vissenbjerg
Aarup Bibliotek|Bredgade 73, Aarup"""),"Assens Kommune","https://via.ritzau.dk/pressemeddelelse/14941338/assens-kommune-klar-med-3-dogns-beredskabsplan?publisherId=13561442&lang=da"),
"Kalundborg": ("klar","31 informationspunkter","Kommunen sætter fysisk information op her, når de normale kanaler er nede. Nogle af punkterne kan også tilkalde akut hjælp, men kommunens liste viser ikke hvilke.", _l("""Biblioteket|Klostertorvet 2, 4400 Kalundborg
Rådhuset|Holbækvej 141B, 4400 Kalundborg
Høng Bibliotek|Odinsvej 27, 4270 Høng
Gørlev Skole|Kalundborgvej 8, 4281 Gørlev
Løve-Ørslev Skole|Bøstrupvej 7, 4270 Høng
Kr. Helsinge Skole|Skolegade 13, 4281 Gørlev
Reersøhuset|Strandvejen 29, Reersø, 4281 Gørlev
Solbjerg Forsamlingshus|Solbjergvej 38, 4270 Høng
Infotavle i Mullerup|Over for Mullerupvej 13, 4200 Slagelse
Jorløse Forsamlingshus|Jorløse Byvej 23, 4470 Svebølle
Buerup Skole|Buerupvej 19, 4450 Jyderup
Reerslev Kulturhus|Reerslevvej 22, 4291 Ruds Vedby
Hvidebækskolen, dør i skolegården|Skolevej 1, 4490 Jerslev
Sæby Forsamlingshus|Sæbyvej 36, 4270 Høng
Svallerup Skole|Præstemarken 3, 4400 Kalundborg
Svallerup Kirke|Svallerup Bygade 3A, 4400 Kalundborg
Infoskab i Bjergsted|Bjergsted Byvej, 4450 Jyderup
Sognehusets opslagstavle, Bregninge|Kalundborgvej 62A, 4593 Eskebjerg
Eskebjerg Bibliotek|Eskebjergvej 67, 4593 Eskebjerg
Aktivitetshus Vesterlunden|Vesterlunden 1, 4460 Snertinge
Svebølle Aktivitetscenter|Centervej 13, 4470 Svebølle
Kulturhus Gimle|Gl. Stationsvej 12, 4591 Føllenslev
Brugsen i Havnsø|Havnevej 8, 4591 Føllenslev
Feriebyens Grillperle, Kaldred|Arnakkevej 9A, 4593 Eskebjerg
Raklev Brugs|Gl. Nyrupvej 1, 4400 Kalundborg
Røsnæs Forsamlingshus|Søbakken 7, 4400 Kalundborg
Infotavle ved gadekæret, Kærby|Kærbyvej 25, 4400 Kalundborg
Rørby Skole|Bakkegårdsvej 15, 4400 Kalundborg
Tømmerup Skole|Tømmerupvej 6, 4400 Kalundborg
Sejerø Brugs|Sejerbyvej 39, 4592 Sejerø
Infotavle ved havnen|Nekselø"""),"Kalundborg Kommune","https://www.kalundborg.dk/demokrati/planer-politikker-og-strategier/beredskabsplaner/fysiske-informationspunkter-i-tilfaelde-af-manglende-digital-kommunikation"),
"Næstved": ("klar","22 informationstavler","Ved længere strømsvigt skriver kommunen her om strøm, vand og varme, og hvor du kan få hjælp eller opholde dig.", _l("""Kommunens administrationsbygning|Rådmandshaven 20, 4700 Næstved
Brohuset ved Græshoppebroen|Ved Broen 1, 4700 Næstved
Dybsø Naturskole|Dybsøvej 66, 4736 Karrebæksminde
Fensmark Bibliotek|Kildegårdsvej 56, 4684 Fensmark
Korskilde Bibliotek|Korskildevej 2A, 4733 Tappernøje
Lille Næstved Skole, Herlufsholmvej|Herlufsholmvej 16, 4700 Næstved
Lille Næstved Skole, Digtervej|Karrebækvej 70, 4700 Næstved
Lille Næstved Skole, Karrebæk|Kirkebakken 41, 4736 Karrebæksminde
Sct. Jørgens Skole|Manøvej 14, 4700 Næstved
Kobberbakkeskolen, Sydby|Parkvej 109, 4700 Næstved
Kobberbakkeskolen, Sjølund|Nygårdsvej 62, 4700 Næstved
Kobberbakkeskolen, Rønnebæk|Englebjergvej 12, 4700 Næstved
Vesterlandsskolen, Hyllinge|Søndergade 20, 4700 Næstved
Vesterlandsskolen, Grønbro|Grønbrovej 1A, 4700 Næstved
Vesterlandsskolen, Fuglebjerg|Sandvedvej 24, 4250 Fuglebjerg
Susåskolen, Glumsø|Åsøvej 5, 4171 Glumsø
Susåskolen, Herlufmagle|Helgesvej 7, 4160 Herlufmagle
Susåskolen, Holsted|Holsted Allé 30, 4700 Næstved
Holmegaardskolen, Toksværd|Tokesvej 1, 4684 Holmegaard
Fladsåskolen, Mogenstrup|Mogenstrup Parkvej 10A, 4700 Næstved
Ellebækskolen, Kildemark|Kildemarksvej 67, 4700 Næstved
Ellebækskolen, Kalbyris|Solsikkevej 20, 4700 Næstved"""),"Næstved Kommune","https://www.naestved.dk/nyheder/nyheder-2026/naestved-kommune-saetter-22-informationstavler-op-til-krisesituationer"),
"Helsingør": ("klar","12 tryghedspunkter","Helsingør Beredskab har peget 12 steder ud. Det ene er Kulturværftet. Resten af listen har vi ikke kunnet finde frit på nettet, så spørg kommunen, hvad der ligger tættest på dig.", [("Kulturværftet","Allegade 2, 3000 Helsingør")],"Helsingør Dagblad","https://helsingordagblad.dk/helsingoer/i-tilfaelde-af-krig-doedt-internet-og-totalt-stroemsvigt-her-er-12-steder-du-skal-kunne-faa-hjaelp"),
"Bornholm": ("undervejs","14 tryghedspunkter på vej","De er planlagt i Allinge-Sandvig, Tejn, Gudhjem, Hasle, Klemensker, Østerlars, Østermarie, Listed, Svaneke, Nexø, Snogebæk, Pedersker, Aakirkeby og Rønne. Adresserne er ikke på plads endnu.", [],"Bornholm.nu","https://bornholm.nu/?Id=139254"),
"Ringsted": ("undervejs","Besluttet, men ikke placeret endnu","Byrådet har sagt ja til at arbejde videre med både tavler og bemandede tryghedspunkter. Idéen er at bruge kirkerne. Mad, vand og tæpper bliver drøftet med Røde Kors.", [],"TV2 Øst","https://www.tv2east.dk/ringsted/her-skal-borgerne-kunne-fa-hjaelp-fb277"),
"Hvidovre": ("klar","3 mulige informationspunkter","Er internet eller telefon nede, åbner kommunen et informationspunkt et af de her steder. Kommunen opretter også nødopkaldsposter, hvor du kan få fat i 112.", [("Rådhuset","Hvidovre"),("Hovedbiblioteket","Hvidovre"),("Sundhedscentret","Hvidovre")],"Hvidovre Kommune","https://www.hvidovre.dk/om-kommunen/beredskab-og-krise/kommunikation-i-krise-og-beredskabssituationer"),
"Lyngby-Taarbæk": ("klar","Opslag på biblioteker og i Borgerservice","Ved længere strømsvigt hænger kommunen nyheder op på bibliotekerne og i Borgerservice. Du kan også høre P4 på 96,5.", [("Borgerservice","Lyngby-Taarbæk Kommune"),("Biblioteket på Taarbæk Skole","Taarbæk"),("Biblioteket i Virumhallen","Virum"),("Biblioteket på Lundtofte Skole","Lundtofte")],"Lyngby-Taarbæk Kommune","https://www.ltk.dk/politik/andre-raad-og-udvalg/beredskab-i-lyngby-taarbaek-kommune"),
"Nyborg": ("klar","4 opslagstavler","Her sætter kommunen information op i en krise. Du kan også høre P4 Fyn på 96,8.", [("Borgerservice, Nyborg Rådhus","Nyborg"),("Nyborg Bibliotek","Nyborg"),("Ullerslev Bibliotek","Ullerslev"),("Ørbæk Bibliotek","Ørbæk")],"Nyborg Kommune","https://www.nyborg.dk/da/om-kommunen/beredskab-i-nyborg-kommune/3-doegns-beredskab-i-nyborg-kommune/"),
"Nordfyn": ("klar","Opslagstavler ved rådhusene og bibliotekerne","Kommunen sætter opslagstavler op ved sine rådhuse og ved Bibliotek- og Borgerservice. Du får også besked på sms og P4 Fyn på 96,8.", [],"Nordfyns Kommune","https://www.nordfynskommune.dk/vores-kommune/beredskab/beredskab-for-skoler-og-dagtilbud/"),
"Svendborg": ("klar","Spørg på plejecentrene","Varer krisen længe, er der personale på kommunens plejecentre, som kan give information og svare på spørgsmål. Er nettet væk, kommer der også besked i lokalradioen på FM.", [],"Svendborg Kommune","https://www.svendborg.dk/borger/beredskab/"),
"Rebild": ("klar","Nødopkaldspost på rådhuset","Svigter telefonerne, kan kommunen bemande en post på rådhuset, der giver akutte meldinger videre til alarmcentralen. Der kan komme flere poster andre steder i kommunen.", [("Rebild Kommunes rådhus","Støvring")],"Rebild Kommune","https://beredskab.rebild.dk/actioncards-og-indsatsplaner/center-arbejdsmarked-og-borgerservice/svigt-af-offentlig-telefoni"),
"Frederikssund": ("info","Besked på sms, men ingen faste steder endnu","Kommunen informerer på sin hjemmeside, på Facebook og med sms til berørte områder. Der står ikke noget om faste steder, hvis nettet er nede. Tilmeld dig sms-varsling, og hav en FM-radio klar. Du kan ringe til kommunen på 47 35 10 00 og spørge.", [],"Frederikssund Kommune","https://www.frederikssund.dk/kommunen/presse-og-design/beredskab/krisestyring"),
}
