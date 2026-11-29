# Session 160 — Utredning: Sök på adress i steg 1 (belägenhetsadress → fastighet). Prio 3 från Max 2026-10-15, utredning först. Ingen kod ändras.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna BH, BI, BJ, BK, exakt de och inga andra.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/lantmateriet.md och övriga docs/ref först. Hitta filer med grep. All körning via bash scripts/k.sh.
- Utredning: ingen fil under startklart/, static/, scripts/, tests/ eller data/ ändras. Enda nya filen är docs/ref/sok_adress_utredning.md (plus STATUS.md/CLAUDE.md enligt Dokumentregler).
- OpenStreetMap, Nominatim och Overpass får inte användas eller föreslås. Ingen deploy, inga mejl, mot Neon bara SELECT. Inga anrop mot Lantmäteriets API med nycklar i denna session.
- Påstå inget om villkor eller pris som inte står i docs/ref, avtal i repot eller Lantmäteriets egna sidor (WebFetch tillåts mot lantmateriet.se och geotorget). Varje uppgift med källa (fil:rad eller URL). Okänt skrivs 'okänt'.
- Hemligheter skrivs aldrig ut; visa bara nyckelnamn. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga, avsluta utan frågor.

## BH — baslinje och dagens fastighetssök
Baslinje enligt CLAUDE.md. Visa hur steg 1 söker fastighet i dag: route, Lantmäteritjänst, nyckelnamn i config, fil:rad.

## BI — Lantmäteriets tjänster för belägenhetsadress
Vilka tjänster ger adress → fastighetsbeteckning (t.ex. Belägenhetsadress Direkt, Belägenhetsadress Sök, Registerbeteckning), vilket avtal/vilken nyckel som redan finns i koden eller docs/ref, vad som saknas, villkor (användningsområde, visning för slutkund, lagring) och kostnad (avgift per anrop, fast avgift). Tabell: tjänst | finns i avtalet ja/nej/okänt | kostnad | villkor | källa.

## BJ — förslag till flöde
Steg 1 med val 'Fastighetsbeteckning' / 'Adress', autocomplete eller sökknapp, vad som visas efter träff, flera fastigheter på samma adress, ingen träff. Påverkan på befintliga tester och KUNDFLODE=0. Storlek (S/M/L) och uppdelning i sessioner om högst 6 beteckningar.

## BK — dokument och avslut
Skriv BH–BJ till docs/ref/sok_adress_utredning.md. STATUS.md och CLAUDE.md enligt Dokumentregler (bara en hänvisning). Commit 1 'docs(session160): utredning sok pa adress', commit 2 'docs: uppdatera CLAUDE.md och STATUS.md', push. python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 160 --bas 9636214. Skriv därefter rapporten.
