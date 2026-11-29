# Session 227 — Rivningsflödet i nivå med eldstad: pilotruta, bara heltal i block/enhet, snurra på Generera, regressionstest för bedömningen (ej deployad)

Claudes beslut 2026-10-20 inom gränsen (rättningar och tester; förslag 1, 2, 3 och 10 i docs/ref/rivning_vs_eldstad_224.md, märkta Claude): samma pilotruta, samma heltalsfilter och samma snurra som i eldstadsflödet (texter och beteenden som Max redan godkänt där), plus regressionstest. Inga nya texter utöver de som redan används i eldstadsflödet. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Eldstadsflödet ska bete sig exakt som tidigare. Montörsflödet (KUNDFLODE=0), kundguide_layout.py och data/byggr/*.json orörda.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under LX, LY, LZ, MA, MB, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md, docs/ref/rivning_vs_eldstad_224.md och session 223 i STATUS/arkivet först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python/JS med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas; nya tester i nya filer. Testsviten tar ca 30 min, längre än Bash-verktygets gräns: kör hela sviten i EN process med Bash-verktygets run_in_background (inte nohup eller &) och vänta med verktyget Monitor eller upprepade förgrundskommandon som läser utdatafilen; dela inte upp sviten; använd ALDRIG ScheduleWakeup (sessionen är headless och avslutas). Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## LX — baslinje
Kräv output/ko/226/KLAR (annars STOPP, bara MB). git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Skriv BASLINJE.

## LY — pilotruta
Rivningsvyn visar samma pilotruta som eldstadsvyn i kundflödet (samma element-mall och samma text ur samma källa, ingen kopierad text), bara när KUNDFLODE=1. Nytt test tests/test_rivning_pilotruta_227.py.
Nyckelord: pilotruta.

## LZ — heltal och snurra
Heltalsfiltret för block/enhet flyttas till en delad funktion som både eldstad och rivning använder (eldstad oförändrat beteende); rivningens API ger samma 422-text för bokstäver som eldstadens. Knappen som genererar rivningens handlingar får samma snurra som eldstadens Handlingar-knapp. Nya tester tests/test_rivning_heltal_snurra_227.py (Playwright + API).
Nyckelord: heltal.

## MA — regressionstest bedömning
Ny tests/test_rivning_bedomning_227.py: alla kombinationer av plan (inom/utanför detaljplan), lovfri ja/nej och kulturhistorisk ja/nej ger förväntad bedömning och förväntade handlingar enligt nuvarande kod (lås dagens beteende; ändra ingen logik). Visa tabellen med kombinationerna i rapporten.
Nyckelord: kombinationer.

## MB — avslut
Skärmbilder output/e2e_227/rivning_steg1.png (pilotruta) och rivning_generera.png (snurra) mot lokal server, öppna med Read och beskriv. Hela sviten enligt Regler; ett test som faller körs en gång till för sig; går det: AVVIKELSE (instabilt). Cache-buster höjs för ändrade JS. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 227 ... (ej deployad)' överst, 'Senast uppdaterad: 2026-10-20 (session 227)'); STATUS.md under 20000 byte (flytta äldsta sessionen till arkivet); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 227 --bas <HEAD från LX> sist; rapporten även till output/korningar/227/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
