# Kort granskning session 159

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-16T06:15:39Z exit=2 grep -l fasad /Users/max/StartKlart/data/byggr/0160.json /Users/max/StartKlart/data/byggr/0115.json /Users/max/StartKlar
- 2026-10-16T06:16:53Z exit=1 python3 scripts/e2e_prod.py --bas http://localhost:8000 --kommun 0160 --ut output/e2e_159_pre/0160 --rokkanal befintlig 
- 2026-10-16T06:19:57Z exit=1 python3 /tmp/snap_fel.py
- 2026-10-16T06:29:54Z exit=1 grep -n step-num\\\|step-label\\\|step-dot\\\|\'Fasad\'\\\|wiz-steps /Users/max/StartKlart/static/index.html /Users/max/
- 2026-10-16T06:30:06Z exit=1 grep -n eld-step4-wrap\\\|elddf\\\|eldlinef /Users/max/StartKlart/static/js/eldstad.js
- 2026-10-16T06:30:28Z exit=1 grep -n function eldWizStep\\\|eld-step4-wrap\\\|eldlinef /Users/max/StartKlart/static/js/eldstad.js
- 2026-10-16T06:30:46Z exit=2 grep -n function wizStep\\\|window.eldWizStep\\\|wizStep = /Users/max/StartKlart/static/js/eldstad.js /Users/max/StartKl
- 2026-10-16T06:37:55Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. Ändra `startklart/rules/kommunkrav.py:450` (TABY) och `:440` (DEFAULT) så att `fasad_rokkanal_typer` blir `['invandig', 'utanpaliggande', 'befintlig']`. Idag står motsägelsen i API-svaret för 0160: `fasad_rokkanal_typer` saknar `befintlig` medan `fasadritning_niva_per_rokkanal.befintlig = 'kravs'`. I praktiken påverkas inget (klienten läser den auktoritativa `fasadritning_niva_per_rokkanal` först), men fallback-fältet strider mot Max beslut 2026-10-12. (nytta: tar bort motsägelsen i API-svaret och synkar fallback med den auktoritativa källan, risk: låg.)
2. Lägg till `data/byggr/<kod>.json`-skriptfilen i både `startklart/data/byggr/` och granska pathvarianterna: hooken under BD föll första greppet mot `/data/byggr/` (riktig path är `startklart/data/byggr/`). Lätt att råka skriva fel. En envariabel i granska.py eller en liten helper (`byggr_path(kod)`) tar bort fallgropen. (nytta: färre fallna greps, risk: låg.)
3. Stegmätarens antal (4 eller 5 steg) uppdateras bara vid panelbyte (eldWizStep), inte vid rokkanal-byte i steg 2. Vid screenshot/UX-granskning i steg 2 syns därför bara 4 steg även när kunden valt `befintlig` som senare ger fasadsteg. Att binda `_eldRokkanalChange` till en `eldWizStep(nuvarandeSteg)`-tick skulle göra stegmätaren konsekvent redan i steg 2. (nytta: UI-konsekvens, risk: låg — ingen funktionell ändring.)
