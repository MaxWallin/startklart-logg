# Kort granskning session 231

## COMMITS
0ec9676 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-21T03:53:16Z exit=1 bash -c for f in /Users/max/StartKlart/startklart/data/byggr/\*.json\; do echo ===  ===\; python3 -c \"import json\; d=j

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## MO baslinje
Status: OK.
## MP kartlaggning
Status: OK.
## MQ forslag kundguide
Status: OK.
## MR avslut
Status: OK.

## FORSLAG
1. **Lagg Vallentunas rattstavade URL i en liten `kommun_lanka`-ordlista** (S, Claude): sitemapen har `marklov-och-rivingslov` men ratt URL ar `marklov-och-rivningslov` — 404 nu, kan ratta vid naste publicering. Nytta: minskar risken att folja felstavad lank. Risk: ingen.
2. **ByggR-dump av `ovriga_typeOfBuilding` + `attachments_page` for 0115, 0117, 0162** (M, Max BankID): kompletterar jamforelsen med fieldDefId och alternativtexter. Nytta: forberedelse for ombudsmodell. Risk: kraver Max BankID + inloggning i tre e-tjanster.
3. **Lagg "Materialinventering"-handling i rivningsflodet** (M, Max): Osteraker och Danderyd kraver det publikt, Norrtalje namner "miljoinventering". Nytta: tacker publika krav i 3 av 5 pilotkommuner. Risk: kraver kontrollavlasning med Max om innehall.
