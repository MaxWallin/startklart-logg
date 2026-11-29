# Kort granskning session 612

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-23T11:10:44Z exit=1 python3 output/korningar/612/hamta_polygon.py
- 2026-11-23T11:12:19Z exit=1 python3 output/korningar/612/rendera.py

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AUD - Geometri och koordinater
Status: OK
## AUE - Generera och kontrollera
Status: OK
## AUF - Avslut
Status: OK

## FORSLAG
1. AUE 1 i spec: `POST /api/generate/eldstad` kraver produkt-id ur verifierad DoP eller uppladdat DoP + konstruktionshandling + fasadritning-formset. En framtida kontrollsession som verkligen vill folja hela zip-flodet bor antingen anvanda ett verifierat produkt-id ur registret (t.ex. Contura i8 Cosi som i session 466) eller lagga till ett spec-steg som specificerar vilken produkt som ska anvandas. Nuvarande spec ar otydlig om detta.
2. Byggnaden ar vriden ca 11 grader fran N-S. Klassificeringen hamnar i N/S/O/V (ingen av NO/SO/SV/NV). Om kund vill se exakt orientering skulle en siffervariant (azimut i grader) under 'FASAD MOT ...' hjalpa - idag sags bara 'OSTER' aven om normalen ar 78.7 grader. Detta ar inget regelbrott, bara en potentiell lasbarhet.
3. Planritningens PNG-version (`generate_planritning_inomhus`) saknar norrpil (bara PDF-versionen har den). PNG anvands bara som debug/intern bild; produktionsvagen lagger PDF-sidan 1 i zip, sa inget akut. Men om PNG nagonsin visas for kund bor norrpil laggas till.
4. Fasadritningens 'A-matt' pa sida 1 (11,10 m) ar horisontellt projektionsavstand langs OBB-langriktningen (dvs x-skillnaden mellan eldstad och genomforing projicerat pa langsidan), medan 'A-matt 12,88 m' i anmarkningarna ar planavstandet. Anmarkningstexten saknar forklaring av skillnaden. Overvaga att forklara att 11,10 m ar horisontell projektion pa fasaden.
