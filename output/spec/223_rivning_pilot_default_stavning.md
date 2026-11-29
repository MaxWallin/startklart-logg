# Session 223 — Rivningsflödet: bara pilotkommunerna, 'Nej' som standard för särskilda förutsättningar, stavning (å/ä/ö). Godkänd av Max i chatten 2026-10-20.

Max beslut 2026-10-20: (1) rivningsflödet visar bara pilotkommunerna (samma lista och samma funktion som eldstadsflödet sedan session 180: Täby 0160, Norrtälje 0188, Vallentuna 0115, Österåker 0117, Danderyd 0162); (2) frågorna under 'Särskilda förutsättningar' (eller motsvarande rubrik i rivningsflödet) har 'Nej' förvalt; (3) alla stavfel i rivningsflödets texter rättas, framför allt svenska ord skrivna utan å/ä/ö (t.ex. 'Soker', 'Kraver bygglov'). Ingen deploy (separat beslut), inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Eldstadsflödet, montörsflödet (KUNDFLODE=0), kundguide_layout.py och data/byggr/*.json orörda.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under LF, LG, LH, LI, LJ, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md och sessionerna 180 och 195 i docs/status_arkiv.md först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII-Python och JS med unicode-escapes för å/ä/ö, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget test tas bort eller skippas. Tillatna testandringar: bara tester vars förväntade text innehåller ett av de rättade felstavade orden (byt till rätt stavning), och tester som förväntar att särskilda förutsättningar saknar förval (byt till förvalt 'Nej'); varje ändrad rad listas i rapporten. Nya tester i nya filer. Sviten tar ca 30 min: använd ALDRIG ScheduleWakeup, Monitor eller bakgrundskommandon (sessionen är headless och avslutas); kör hela sviten i sex delar i förgrunden, timeout 600000 per anrop: tests/test_[a-d]*.py, test_[e-f]*.py, test_[g-l]*.py, test_[m-r]*.py, test_[s]*.py, test_[t-z]*.py. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## LF — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Visa var rivningsflödets kommunlista byggs, var 'Särskilda förutsättningar' finns (grep -i 'rskilda\|sarskilda' i static/, startklart/, templates/) och vilka filer som hör till rivningsflödet (static/js/rivning.js, startklart/rules/rivningsplan.py m.fl.). Skriv BASLINJE.

## LG — bara pilotkommunerna
Rivningsflödets kommunval använder samma pilotlista/funktion som eldstadsflödet (ingen ny lista). API:t för rivning ger samma 422-pilottext som eldstad för en kommun utanför piloten, om eldstad gör det. Nytt test tests/test_rivning_pilot_223.py (lista i UI och API).
Nyckelord: pilotkommun.

## LH — 'Nej' som standard
Varje fråga under särskilda förutsättningar har 'Nej' förvalt när steget öppnas; användaren kan välja 'Ja'. Visa i rapporten listan med frågorna (ordagrant). Påverkar förvalet vilka handlingar som krävs: visa att resultatet med alla 'Nej' är detsamma som tidigare när användaren valde 'Nej' själv. Nytt test i tests/test_rivning_default_223.py (Playwright mot lokal server).
Nyckelord: förvalt.

## LI — stavning
Gå igenom ALLA användarsynliga texter i rivningsflödet (JS, HTML, Python som bygger texter, PDF-texter i rivningsplan.py, guidetexter för rivning). Gör en tabell: fil, rad, före, efter. Rätta tydliga fel (saknade å/ä/ö, felstavning). Osäkra ord (t.ex. rivningsplan.py 'rr', 'skälläge') listas under 'Osäkra — ej ändrade' och ändras inte. Ändra inte betydelsen av någon text. Ny test tests/test_rivning_stavning_223.py som söker efter en lista med kända ASCII-felstavningar ('Soker', 'Kraver', 'Atgard', 'Ansokan', 'Rivningsatgard' m.fl. som hittas) i rivningsflödets filer och kräver noll träffar. Skärmbilder output/e2e_223/rivning_steg1.png ... för varje steg i rivningsflödet (Täby 0160 LAHÄLL 12:9) mot lokal server; öppna med Read och beskriv.
Nyckelord: stavning.

## LJ — avslut
Hela sviten i sex delar; ett test som faller körs en gång till för sig; går det: AVVIKELSE (instabilt). Cache-buster höjs för ändrade JS. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 223 ... (ej deployad)' överst, 'Senast uppdaterad: 2026-10-20 (session 223)'); STATUS.md under 20000 byte (flytta äldsta sessionen till arkivet); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 223 --bas <HEAD från LF> sist; rapporten även till output/korningar/223/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
