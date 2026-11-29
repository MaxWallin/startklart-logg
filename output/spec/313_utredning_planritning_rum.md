# Session 313 — Natt: utredning + skisser for planritningen (rummet namngivet, ytterv. 0,3 m, innervaggar runt rummet). Bara utredning, ingen produktkod. Grenen natt/2026-10-28.

Max beslut 2026-10-28 22:30-22:45: planritningen alternativ A — rummet dar eldstaden star namnges och ritas. Ytterväggar ritas med fast tjocklek 0,3 m (kunden fragas inte) sa att rummet kan markeras innanfor med innervaggar (0,1 m). Planritning for overvaning: Godkanns INTE (bara planet dar eldstaden star, som i dag). Utredningen godkand att koras i natt. Bakgrund: output/kartlaggning_311/sammanstallning.md (planritningen ska visa placering i byggnaden och rokkanal; exempelritningarna visar rum och innervaggar).

Las om den har filen efter varje kontextsammanfattning. Rapportera under YZ, ZA, ZB, exakt de och inga andra.

## Regler
Som 252_specmall_regler_baslinje.md ## Regler (las den), med detta: nattsession pa grenen natt/2026-10-28 (finns, med 312; git switch natt/2026-10-28 och git pull --ff-only; skapa den inte pa nytt). Push bara grenen. Ingen produktkod (startklart/, static/, data/) andras; skisserna gors med egna skript under output/utredning_313/ som far importera produktens ritfunktioner (bara lasa/anropa). Kor INTE hela sviten och inga tester behovs utom test_docs_storlek. Chrome far anvandas bara mot lokal server for skarmbilder av dagens steg (forst python3 -m scripts.chrome_preflight; faller den: hoppa over skarmbilder och skriv det).

## YZ — nulage i koden
Las och beskriv med fil:rad: (1) hur planritningen genereras (ritmotor, var ytterkonturen kommer ifran — Lantmateriets byggnadsyta?, skala, linjetjocklek, hur eldstad/skorsten markeras, var rumsnamn eventuellt anvands); (2) stegen byggnad -> vaningsplan -> rum -> planritning i static/js/eldstad.js: vilka falt finns (rum? antal vaningar?), vad skickas till /api/generate/eldstad, hur placering (placement_x/y) klickas; (3) vaggvarningen (avstand till yttervagg) och hur den raknar; (4) vilka tester som laser planritningens innehall (tester som skulle beroras av en andring). Skarmbild av dagens planritningssteg (dator + iPhone-storlek) om Chrome fungerar.
Nyckelord: nulage.

## ZA — skisser
Skript output/utredning_313/skiss.py som ritar tre varianter av planritningen for MARGRETELUND 13:4 (0117) och LAHALL 12:9 (0160), med produktens egen ritstil dar det gar, till PNG och PDF under output/utredning_313/:
- V1: ytterväggar som dubbla linjer 0,3 m inat fran konturen; rummet som rektangel med innervaggar 0,1 m dar rummet ligger mot en eller tva ytterväggar; rumsnamn (t.ex. 'VARDAGSRUM') och rummets matt (bredd x djup, m med en decimal) i rummet; eldstaden markerad som idag; ovriga huset tomt (ingen rumsindelning).
- V2: som V1 men bara rumsnamnet, inga matt pa rummet.
- V3: som V1 men rummet som skuggad yta (ljusgra) i stallet for innervaggar.
Plus UI-skiss (enkel PNG, inte kod i produkten) for hur kunden markerar rummet: (a) dra en rektangel i planritningen (tva horn, fastnar mot ytterväggarnas insida), (b) ange bredd och djup och valj vilket horn rummet ligger i, (c) ange bara rumsnamn och lat rummet bli 'hela huset' (ingen ny ruta). For varje: antal klick, hur det fungerar pa mobil, risker.
Oppna varje PNG med Read och beskriv den.
Nyckelord: skiss.

## ZB — forslag och avslut
output/utredning_313/forslag.md: rekommenderad variant (ritning + UI) med skal, beroda filer och tester, uppskattad storlek (antal sessioner), och vad som behover Max beslut (t.ex. obligatoriskt eller frivilligt rum, rumsnamn som fritext eller lista: Vardagsrum, Kok, Allrum, Sovrum, Hall, Kallare, Annat). Commit output/utredning_313/ (PNG under 500 kB, PDF under 1 MB) med STATUS.md i SAMMA commit ('## ⏳ Session 313 (2026-10-28) — ...' overst, 'Senast uppdaterad: 2026-10-28 (session 313)'), STATUS.md under 20000 byte, rubrik 'feat(session313): ...'. git push grenen. main orord (visa). Uppdatera output/natt/2026-10-28.md (lagg till 313). Servern stoppad. granska.py --session 313 --bas <grenens HEAD fore> sist; rapporten aven till output/korningar/313/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
