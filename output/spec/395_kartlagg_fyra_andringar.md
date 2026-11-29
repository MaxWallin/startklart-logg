# Session 395 — Kartlaggning (ingen andring): Max fyra andringar 2026-11-04 kvall. Dagtid pa main. Ingen deploy, ingen kodandring.

Max 2026-11-04 17:0x (byggs i 396; testandringar och deploy nar gront Godkanns):
1. Startsidan: kortet 'Bygga nytt' tas bort bland 'Kommer snart'.
2. Eldstadsflodet, sektionen Rokkanal i steg 2: 'Ny invändig rökkanal' blir 'Kommer snart' (ej valbar, samma utseende som 'Ny utanpåliggande skorsten'). Kvar valbart: 'Befintlig skorsten'.
3. Rummet som rokkanalen passerar pa overvaningen: 'Sovrum' blir forsta alternativet.
4. 'Hall' tas bort ur rumsvalen bade pa overvaningen och nedervaningen (det kan skrivas i 'Annat'). Varje lista ska ha exakt 4 alternativ som alla ryms pa EN rad (dator 1440 och iPhone 390).

Las om den har filen efter varje kontextsammanfattning. Rapportera under JP, JQ, exakt de och inga andra.

## Regler
Las CLAUDE.md och STATUS.md forst. All korning via bash scripts/k.sh. INGEN fil andras utom STATUS.md, docs/status_arkiv.md (rotation) och output/spec/395_kartlaggning_resultat.md. Bilder far tas mot LOKAL server (bash scripts/k.sh bash scripts/server.sh start|stop, KUNDFLODE=1) med hjalpskript under output/kartlaggning_395/; oppna dem med Read. Inga tester behover koras, hela sviten kors inte. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## JP — kartlaggning
git switch main, git pull --ff-only, HEAD = origin/main (visa alla 40 tecken). Baslinje enligt CLAUDE.md. Bilder FORE (dator 1440x900 + iPhone 390x844): startsidan, steg 2 sektionen Rokkanal, steg 3 med rumsvalen for nedervaning och overvaning (visa hur man far fram overvaningsfragan). For VARJE punkt 1-4 med grep och lasning (visa kommandona): filer/funktioner/rader i static/ (index.html, js/*.js, css) och startklart/ (routes, generators, handlingstexter, guide, mejl) som beror punkten; punkt 2: vilka falt/varden 'ny invändig rökkanal' satter (rokkanal-varde), var det anvands (handlingar, fasadritning, guide, konstruktionshandling, kommunkrav) och vad som maste fungera nar valet inte langre kan goras (befintlig blir enda valbara; ska den vara forvald?); punkt 3-4: nuvarande alternativ i varje lista i ordning, var listorna definieras, om 'Hall' anvands i PDF/handlingstext/planritning, och vilka 4 alternativ som blir kvar per lista (finns fler an 4 efter att Hall tagits bort: redovisa tydligt — Max maste da valja). Testfiler i tests/ OCH scripts/e2e_prod.py som laser nuvarande beteende — grep efter id, klasser OCH synliga texter ('Bygga nytt', 'Ny invändig rökkanal', 'invandig', rokkanal-vardet, 'Hall', 'Sovrum', rumsnamnen, ordningen) och ord i PDF-kontroller; typ (a) fyller/klickar UI som andras, (b) kontrollerar text/synlighet/antal/ordning, (c) beror inte. Kom ihag test_frontend_kontrakt.py, test_frontend_sektioner.py, test_frontend_klick.py och startsidans tester. Skriv resultatet till output/spec/395_kartlaggning_resultat.md: tabell per punkt (fil | rad | typ | vad som maste andras), ett forslag pa EN byggsession om hogst 5 beteckningar och exakt rad 'Tillatna testandringar: <filer, kommaseparerade>'. Skriv KARTLAGGNING.
Nyckelord: KARTLAGGNING.

## JQ — avslut
STATUS.md: '## Session 395 (2026-11-04) — Kartläggning: fyra ändringar (startsida, rökkanal, rumsval)' overst, 'Senast uppdaterad: 2026-11-04 (session 395)', under 20000 byte, test_docs_storlek passerar. Commit + push main. spegla_docs.py. Server stoppad. granska.py --session 395 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/395/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
