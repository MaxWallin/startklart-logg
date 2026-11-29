# Session 234 — Deploy av data: rökrörsdiameter för 29 Jøtul in i registret (Neon) ur rokror_232.csv. Godkänd av Max i chatten 2026-10-21 08:25.

Max beslut 2026-10-21 08:25: inläsning av 232:s granskade förslag Godkänns (högst 40). Claudes granskning av 232 (bd634cc), grön med undantag: 37 FORSLAG, men Claude läste själv tabellerna 'Tekniske data' i manualerna och undantar 8 rader: F 100 ECO.2 (4 rader, värdet '150/125' är stosens innerdiameter med två alternativ) och F 200 V2/F 205 V2 (4 rader, '144' är stosens innerdiameter enligt den tyska tabellen 'Anschlussstutzen (fuer Rauchrohr aussen) Innendurchmesser'; manualen rekommenderar Ø150). Stjärnan i '150*' (F 134-137, F 500, F 520, F 620) gäller bara tillbehöret NVI 3000 (Ø125) — standard är 150. Kvar: exakt 29 rader, 21 × 150 och 8 × 125 (F 105-serien). Skrivning: specs.rokror_diameter_mm = värdet och kalla_falt.rokror_diameter_mm = 'anvisning', exakt 29 rader, inga andra fält. Ingen deploy av kod, inga mejl, inga kommandon mot servern (inte heller läsande ssh), ingen webbhämtning.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under NA, NB, NC, ND, exakt de och inga andra.

## NA — baslinje och kontroll före
git switch main, git pull --ff-only, HEAD = origin/main (visa). output/ko/232/KLAR ska finnas. Opushade commits som inte är sessionens egna eller smutsig arbetskatalog från annan session: STOPP. Visa ur inbox/dop/rokror_232.csv att det finns exakt 37 FORSLAG och att filtret (status FORSLAG och modell som INTE börjar med 'F 100', 'F 200 V2' eller 'F 205 V2') ger exakt 29 rader, alla Jøtul, 21 med 150 och 8 med 125 (alla 125 är F 105-serien), alla med kalla_rad som innehåller värdet och 'mm'; annars STOPP. SELECT nuvarande specs.rokror_diameter_mm, kalla_falt och stos_ytterdiameter_mm för de 29 produkt_id (rokror_diameter_mm ska vara tomt; satt: STOPP). SELECT totalt antal produkter med rokror_diameter_mm (före, väntat 94). Spara output/korningar/234/fore.json. Skriv BASLINJE.

## NB — skript med torrkörning
Skriv scripts/skriv_rokror_234.py med samma mönster som scripts/skriv_rokror_225.py (jsonb-merge, inget annat fält rörs), som läser rokror_232.csv och filtrerar exakt enligt NA; utan skrivflagga bara utskrift; med skrivflagga kräver det --bekrafta 29 och att antalet stämmer. Nytt test tests/test_skriv_rokror_234.py med patchad DB (ingen Neon): filtret undantar F 100/F 200 V2/F 205 V2, 125 skrivs som 125, fel --bekrafta avbryter. Kör torrkörningen: exakt 29.
Nyckelord: torrkörning.

## NC — skrivning och kontroll
- Kör kommandot under NC i prompten (ordagrant, en gång).
- SELECT efteråt: de 29 raderna har rätt värde (21 × 150, 8 × 125) och kalla 'anvisning'; totalt med rokror_diameter_mm = före + 29; stos_ytterdiameter_mm orörd; per varumärke: Contura 48, Jøtul 61. Lista de 11 Jøtul som fortfarande saknar värde.
Nyckelord: rokror_diameter_mm.

## ND — avslut
- VÄNTA PÅ SVITEN SÅ HÄR (Monitor och ScheduleWakeup avslutar den headless sessionen): starta 'bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_234.log 2>&1"' med Bash-verktygets run_in_background, vänta sedan med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail på loggen tills slutraden finns. Avsluta ALDRIG turen medan något kör. Ett test som faller körs en gång till för sig; går det: AVVIKELSE (instabilt). Faller ett test på grund av den nya datan: ändra inte testet, redovisa.
- docs/ref/rokror_dop_tackning.md: rad 'Inläst i registret 2026-10-21 (session 234): 29 Jøtul ur rokror_232.csv (21 × 150 mm, F 105-serien 125 mm); undantagna F 100 ECO.2 (150/125) och F 200/205 V2 (144 = stosens innerdiameter)'. Commit med STATUS.md i SAMMA commit ('## ✅ Session 234 ...' överst, 'Senast uppdaterad: 2026-10-21 (session 234)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main.
- spegla_docs.py. Servern stoppad. granska.py --session 234 --bas <HEAD från NA> --inga-arkiv sist; rapporten även till output/korningar/234/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
