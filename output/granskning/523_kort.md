# Kort granskning session 523

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-13T18:13:10Z exit=1 python3 -c import fitz\; d=fitz.open\(\'/tmp/523_orig_plan.pdf\'\)\; print\(\'pages\'\, d.page_count\)\; \[print\(\'----
- 2026-11-13T18:20:55Z exit=1 python3 /Users/max/StartKlart/output/exempel_523/pw_523.py
- 2026-11-13T18:22:06Z exit=1 python3 /Users/max/StartKlart/output/exempel_523/pw_523.py
- 2026-11-13T18:22:34Z exit=1 python3 /Users/max/StartKlart/output/exempel_523/pw_523.py
- 2026-11-13T18:23:44Z exit=1 python3 /Users/max/StartKlart/output/exempel_523/pw_523.py
- 2026-11-13T18:24:24Z exit=1 python3 /Users/max/StartKlart/output/exempel_523/pw_523.py
- 2026-11-13T18:24:58Z exit=1 python3 /Users/max/StartKlart/output/exempel_523/pw_523.py
- 2026-11-13T18:25:44Z exit=1 python3 /Users/max/StartKlart/output/exempel_523/pw_523.py
- 2026-11-13T18:28:18Z exit=1 python3 /Users/max/StartKlart/output/exempel_523/pw_523.py
- 2026-11-13T18:31:02Z exit=1 python3 /Users/max/StartKlart/output/exempel_523/pw_523.py
- 2026-11-13T18:32:37Z exit=1 python3 /Users/max/StartKlart/output/exempel_523/pw_523.py

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ADB — exempel-planritning
Status: OK
## ADC — 522 genom riktigt flode
Status: OK

## FORSLAG
- Pw_523.py anvander ett direktsatt eldPlacement + _eldSetInnervFinns('nej')
for att komma forbi canvas-klick i steg 3. Om Max vill ha en 100 % UI-klickad
session skulle en session for att ritverktyget tar emot `click`-event pa
canvas:en i eldp3 vara rimlig (kraver pixel-koordinater fran localbounds).
- Bannerbilden visar "Ladda ner allt (zip) ↓" i botten pa resultatsidan.
Om Max vill kan vi lagga till sessionsbestamd sista Observera-rad som visar
stos-vardet som kand (nu syns Observera-radet eftersom skorstens-DoP for
NVI 3000 inte har stosvarde — inte nagot bannerproblem for 522).
- Exempel-planritningen ar en bild av Lahäll 12:9 genererad med NVI 3000
(skorsten-DoP:en kommer med i paketet). Om en annan fastighet vill anvandas
som exempel-illustration behover polygon + byggnader (coords_sweref) fran
Lantmateriet hamtas pa nytt.
