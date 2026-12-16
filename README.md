# preppingdanmark.dk

Statisk side. Alt bygges fra `_build/` og `data/` til `_site/`, som GitHub Actions sender til Simply.

    python3 _build/build.py      # byg
    python3 _build/validate.py   # tjek links, titler og struktur

| Sti | Indhold |
|---|---|
| `_build/indhold_a.py`, `indhold_b.py` | Teksten i guiderne |
| `_build/build.py` | Forside, værktøjer, om-side, sitemap |
| `_build/skabelon.py` | Menu, bund, varekort, SEO |
| `_build/priser.py` | Henter priser og lager fra Partner-ads |
| `data/produkter.json` | Varerne. Tilføj en ny med butik, id fra feedet, navn, pris, billede og sti |
| `data/butikker.json` | Banner-id og feed-id pr. butik |
| `assets/` | CSS, JS, fotos |

Workflowet kører ved hvert push og hver morgen kl. 04.23 UTC, så priserne er friske.
Retter du i teksten, så opdatér `OPDATERET` i `skabelon.py`.
