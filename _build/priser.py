"""Henter dagens priser og lagerstatus fra Partner-ads' produktfeeds.

Kører i GitHub Actions hver morgen. Fejler en butik, beholdes den sidst kendte
pris, så siden aldrig mister varer. Spring på over 60 % ignoreres og logges.
"""
import datetime, io, json, os, sys, urllib.request
import xml.etree.ElementTree as ET
ROD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTNER = "29233"
NAVN = "PreppingDanmark-prisrobot/1.0 (+https://preppingdanmark.dk/om-os/)"
DAG = os.path.join(ROD, "data/priser-dag.json")  # gemmes mellem kørsler af actions/cache
def main():
    sti = os.path.join(ROD, "data/produkter.json")
    data = json.load(open(sti, encoding="utf-8"))
    butikker = json.load(open(os.path.join(ROD, "data/butikker.json"), encoding="utf-8"))
    gemt = {}
    if os.path.exists(DAG):
        gemt = json.load(open(DAG, encoding="utf-8"))
        for k, x in gemt.get("varer", {}).items():
            if k in data["varer"]:
                data["varer"][k].update(x)
        data["opdateret"] = max(data["opdateret"], gemt.get("dato", ""))
        json.dump(data, open(sti, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if gemt.get("dato") == datetime.date.today().isoformat():
        print("Dagens priser er allerede hentet"); return
    ok = 0
    for kode, b in butikker.items():
        varer = {v["id"]: (k, v) for k, v in data["varer"].items() if v["butik"] == kode}
        if not varer:
            continue
        url = ("https://www.partner-ads.com/dk/feed_udlaes.php?partnerid=%s&bannerid=%s&feedid=%s"
               % (PARTNER, b["banner"], b["feedid"]))
        try:
            raa = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": NAVN}), timeout=180).read()
            set_ = set()
            for _, el in ET.iterparse(io.BytesIO(raa)):
                if el.tag != "produkt":
                    continue
                pid = (el.findtext("produktid") or "").strip()
                if pid in varer and pid not in set_:
                    set_.add(pid)
                    k, v = varer[pid]
                    ny = float((el.findtext("nypris") or "0").replace(",", "."))
                    if ny > 0 and abs(ny - v["pris"]) / v["pris"] <= 0.6:
                        if ny != v["pris"]:
                            print("PRIS %s: %s -> %s" % (k, v["pris"], ny))
                        v["pris"] = ny
                    elif ny > 0:
                        print("ADVARSEL %s: springer %s -> %s over" % (k, v["pris"], ny))
                    lager = (el.findtext("lagerantal") or "").strip().lower()
                    v["lager"] = lager not in ("out of stock", "out_of_stock", "nej", "0")
                el.clear()
            # Er varen helt væk fra feedet, er den taget af hylden.
            for pid, (k, v) in varer.items():
                if set_ and pid not in set_:
                    v["lager"] = False
                    print("IKKE I FEED: %s (%s)" % (k, b["feed"]))
            ok += bool(set_)
        except Exception as e:
            print("FEJL %s: %s" % (b["feed"], e))
    if ok:
        data["opdateret"] = datetime.date.today().isoformat()
        json.dump(data, open(sti, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        json.dump(dict(dato=data["opdateret"], varer={k: dict(pris=v["pris"], lager=v["lager"]) for k, v in data["varer"].items()}),
                  open(DAG, "w", encoding="utf-8"))
    print("%d af %d butikker opdateret" % (ok, len(butikker)))
if __name__ == "__main__":
    main()
