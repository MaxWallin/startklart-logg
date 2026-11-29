# Kort granskning session 614

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-23T12:38:02Z exit=1 ls /Users/max/StartKlart/templates
- 2026-11-23T12:38:03Z exit=1 ls /Users/max/StartKlart/startklart/templates

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AUJ — Sok
Status: OK
## AUK — Forslag
Status: OK
## AUL — Avslut
Status: OK

## FORSLAG
- Behall `kortnamn()` i `startklart/rules/nvi3000.py` sa att fasadritningen kan skriva 'NVI, fall 2' i Not 1 nar skorstenen de facto ar en NVI-produkt; en kommande vidgning bor lasa produktens tillverkare (Premodul/NVI/Schiedel) och visa det, inte hardkoda NVI.
- Nar regelandringen i `data/regler/kontrollplan_eldstad.json` ska godkannas: bifoga BFS 2024:7-citat i `kalla` eller skapa `data/regler/bfs_2024_7_skorstenshojd.json` sa att `skorstenshojd_nvi3000.json` kan hanvisa till den primart och NVI-dokumentet blir sekundar kalla.
- `/api/regler/skorstenshojd_nvi3000` levererar fortsatt utgivaren 'NVI Industrier AB (NVI 3000)' till UI-detalj-rutan (eldstad.js:4584). Om Max vill att detaljrutan ska leda med 'BFS 2024:7 4 kap. 16 §' kraver det en kompletterande regel-post i `data/regler/`, inte bara en textpatch.
