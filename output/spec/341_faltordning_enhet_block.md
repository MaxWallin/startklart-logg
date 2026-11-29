# Session 341 — Steg 1 (fastighet): faltordning Trakt / Enhet / Block i stallet for Trakt / Block / Enhet. Dagtid pa main. Ingen deploy.

Max 2026-10-30 21:20 i chatten: 'Byt ordning. (Men dolj inte block)'. Skal: Norrtälje Uven 3 och Danderyd Menja 6 har inget block; kunden skrev 3 i Block (339 lade till en fallback pa servern). Faltens id, namn, platshallare och logik oforandrade; bara ordningen i HTML (och darmed tabb-ordningen) byts.

Las om den har filen efter varje kontextsammanfattning. Rapportera under CP, CQ, exakt de och inga andra.

## Regler
Las CLAUDE.md och STATUS.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII, enkla citattecken. Hogst 60 rader per Write/Edit. Inget befintligt test andras, tas bort eller skippas; laser ett test fast ordningen: STOPP efter CP, lista testet och raden. HELA SVITEN KORS INTE. Anvand aldrig ScheduleWakeup eller Monitor. Dod aldrig processer utanfor Playwrights egen Chromium. Ingen deploy, inga mejl, inga kommandon mot servern startklart.ai. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## CP — andring
git switch main, git pull --ff-only, HEAD = origin/main (visa). Krav output/ko/340/KLAR (deployen ska vara klar fore denna commit). Baslinje enligt CLAUDE.md. I static/index.html: flytta div.field med Enhet fore div.field med Block i alla fyra fastighetsformular (eld-*, rv-*, kb-*, sol-*; ca rad 103-108, 311-316, 456-461, 1162-1167). Kontrollera att ingen JS/CSS bygger pa ordningen (grep nth-child, querySelectorAll('.field')[...] m.m.) och att guiden/texter som namner 'block och enhet' inte blir fel (lista dem, andra inte). Nytt test tests/test_faltordning_341.py (statisk + Playwright 1280x900 och 390x844 i eldstads- och rivningsflodet): Enhet-faltet kommer fore Block-faltet i DOM och visuellt (getBoundingClientRect: pa iPhone ovanfor eller till vanster), sok med Trakt 'Uven', Enhet '3' (Block tomt) ger traff mot lokal server om testdata finns, annars bara DOM-kontrollen. Berorda tester: test_faltordning_341.py, test_fastighet_utan_block_339.py, test_block_enhet_heltal_185.py, test_rivning_*.py som ror steg 1, test_frontend_kontrakt.py, test_docs_storlek.py -q -rs. Mal 0 failed, 0 skipped. Bilder 390x844 av steg 1 i eldstad och rivning till output/e2e_341/; oppna med Read. Skriv BASLINJE.
Nyckelord: BASLINJE.

## CQ — avslut
STATUS.md: '## Session 341 (2026-10-30) — Fältordning Trakt / Enhet / Block' overst (skriv med a), 'Senast uppdaterad: 2026-10-30 (session 341)', under 20000 byte. Commit 'fix(session341): faltordning trakt enhet block' + push main. spegla_docs.py. Servern stoppad. granska.py --session 341 --bas <HEAD vid start> sist; rapporten aven till output/korningar/341/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
