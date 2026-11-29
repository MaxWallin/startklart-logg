# 613 — Kartlaggning: tillverkarnas regler for skorstenshojd, taklutning och skorstenens placering, jamfort med NVI 3000. Bara kartlaggning. Ingen kodandring. Ingen deploy.

Dagsession 2026-11-23. Max: hitta fler kallor for taklutning och skorstenens placering; handlingarna ska hanvisa till 'branschstandard' snarare an 'NVI 3000'; leta i andra tillverkares anvisningar. Lokala kallor finns: output/produktinfo/ (contura, schiedel, jotul; manifest.json) och docs/regler/skorstenshojd_nvi3000.md + data/regler/skorstenshojd_nvi3000.json (nuvarande regel, rors inte). Natverk: bara GET mot tillverkarnas publika webbplatser (Schiedel, Premodul, Jeremias, Nordpeis, Jotul, Contura, Kvarnstrands/Skorstensbolaget om de har publika anvisningar), robots.txt, minst 1 s mellan anrop, tak 40 nya PDF och 200 MB, sparas under output/korningar/613/kallor/.

## AUG — Leta
1. Sok i lokala PDF:er (pdftotext) efter avsnitt om skorstenshojd/mynning/nock/taklutning/avstand till tak/'over taket'/'NVI'/'EN 15287'/'BBR'. Redovisa per fil: sida, ordagrant citat (hogst 3 rader), vilken regel.
2. Komplettera med publika anvisningar fran tillverkare som saknas lokalt (lista ovan). Spara PDF:erna.

## AUH — Jamfor
Tabell: kalla (tillverkare, dokument, version/datum, sida) / regel for taklutning <= 25 grader / > 25 grader / horisontellt avstand till nock / minsta hojd over tak / hanvisar till (NVI 3000, EN 15287-1, BBR, eget) / skillnad mot data/regler/skorstenshojd_nvi3000.json. Markera dar tillverkarna ar strangare eller mildare an NVI 3000. Lista ocksa sotarens/SSR:s och Boverkets (BBR 5:4) formuleringar om de citeras i kallorna.
Slutsats: finns en gemensam 'branschstandard' som flera tillverkare hanvisar till? Forslag pa formulering i handlingarna (Max beslutar; inget andras).

## AUI — Avslut
Rapport output/korningar/613/rapport.md (tabell, citat med fil+sida, URL:er, forslag). output/ committas inte om git-ignorerat; inga commits i startklart/, data/, docs/regler/ eller tests/. Sist: HEAD main, git status, raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
