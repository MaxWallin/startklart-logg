# Session 205 — Kakelugn (Allmoge 520) hela flödet: varför fastnar fasadförhandsvisningen?

Granskning av deploy 203: i produktion syns konstruktionshandlingskravet i steg 2 för Contura Allmoge 520 (EN 15250, vikt saknas), men e2e_203_kakelugn.py föll fyra gånger på att fasadförhandsvisningen aldrig blev klar (90 s). De fem kommunerna med andra eldstäder fungerade. Rapporten påstod att flödet med uppladdad fil var verifierat lokalt i 201 — det stämmer inte (201 fejkade steg 3 via DOM). Hela kakelugnsflödet är alltså inte bevisat någonstans. Inom gränsen: felsökning och rättning av fel. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), ingen körning mot produktionens webbplats, mot Neon bara SELECT, ingen ändring i DB eller data/byggr/*.json.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under IR, IS, IT, IU, exakt de och inga andra.

## IR — baslinje
git switch main, git pull --ff-only, ren arbetskatalog, HEAD = origin/main (väntas bfbc54b eller senare från 204). python3 scripts/baslinje.py --head <HEAD>. Skriv BASLINJE.

## IS — återskapa lokalt
- Lokal server KUNDFLODE=1. Riktiga klick (inga eldGenerate/DOM-genvägar): Täby LAHÄLL 12:9, Contura Allmoge 520, befintlig skorsten, ladda upp en liten test-PDF som konstruktionshandling, planritning, fasadsteget med standardvärden, Handlingar, sista sidan. Använd scripts/e2e_203_kakelugn.py som grund men mot localhost.
- Fastnar förhandsvisningen: visa konsolfel, nätverksanrop (status och svar för förhandsvisningens endpoint) och serverloggen för samma tidpunkt. Jämför med Contura 510 i samma flöde.
- Kör samma sak för en annan EN 15250-produkt (t.ex. Sonya 503) och en vanlig kamin.
Nyckelord: förhandsvisning.

## IT — orsak och rättning
- Fastställ orsaken med utdata (t.ex. saknade mått för kakelugnen i registret, fel i fasadritningen för EN 15250, skriptfel, tidsgräns). Skriv 'orsaken är inte fastställd' om utdata inte visar den.
- Är det ett fel i koden: rätta det, med nytt test i ny testfil tests/test_kakelugn_flode_205.py (gärna Playwright hela vägen till sista sidan med uppladdad konstruktionshandling). Befintliga tester oförändrade. Är det bara skriptet: rätta skriptet. Kräver rättningen ändrade texter, nya fält eller ändrade krav: STOPP och rapportera (Max beslutar).
- Skärmbilder output/e2e_205/kakelugn_fasad.png, kakelugn_sista.png (dokumentlistan med konstruktionshandlingen); öppna med Read och beskriv. Visa zip-innehållet för kakelugnskörningen.
Nyckelord: kakelugn_sista.png.

## IU — avslut
- Hela sviten: alla befintliga gröna + nya, 1 skipped.
- Commit med STATUS.md i SAMMA commit ('## ⏳ Session 205 (2026-10-19) — ... (ej deployad)' överst, 'Senast uppdaterad: 2026-10-19 (session 205)'); test_docs_storlek passerar. Push main.
- spegla_docs.py. Servern stoppad. granska.py --session 205 --bas <HEAD från IR> --inga-arkiv sist, rapporten efter och även till output/korningar/205/rapport.md. VPS: ej kontrollerad (inga serverkommandon). Skriv ordet granska.
