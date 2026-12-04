# Kort granskning session 766

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-12-03T17:26:55Z exit=1 ls /Users/max/StartKlart/claude/regler/

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BOG
### PDF-bygget
Status: OK
## BOH
Status: OK
## BOI
Status: OK
## BOJ
Status: OK

## FORSLAG
1. Session BA (nasta session): lagg `startklart/rules/sektion.py` med
`sektionsritning_niva(...)` och `sektionsritning_niva_per_rokkanal(...)`
plus binding i `/api/actions/kommunkrav/{kod}`. Inga byggr-andringar.
Regelexpert-granskning fore kon enligt regel 433.
2. Session BB: skriv `startklart/generators/sektion.py` med minsta
innehallet (bjalklag + tak + rokkanal + mattkedja mynning over
taktackning + titelblock). Lagg till snittlinje A-A i
`startklart/generators/planritning_eldstad.py`. Anrop fran
`routes/eldstad.py` nar `sektionsritning_niva != None`.
3. Session BC: produkt-specifika etiketter (Premodul-avstand per
bjalklag-isolering, NVI 3000-stag).
4. Session BD: fylla `logiska_nycklar: ['sektion']` i byggr-filer
(0114, 0138, 0139, 0183, 0184, 0187) och lagga `'sektion':
'Sektionsritning'` i `_HANDLING_DEFAULT_ETIKETT`. Skriv ny byggr-fil
for 0136 Haninge.
5. Sakert val for mynningshojd: `max(1,0 m over taktackning, over
nock)`. Projektets NVI3000-regel fall 1/2/3 behalls eftersom Max
besluta - under-nock-anvisningen anvands ej som sakert val, bara
som grund for ritningsvarningen.
