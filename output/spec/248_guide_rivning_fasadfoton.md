# Session 248 — Rivningsguiden påminner om fasadfoton i Danderyd och Norrtälje. Ingen deploy.

Max 2026-10-22 09:00: Godkänns ('Ska guiden påminna om fasadfoton i Danderyd och Norrtälje när kunden inte har laddat upp några?'). Underlag: docs/ref/rivning_etjanst_231.md (Danderyd: 'Fotografier av byggnadens alla fasader som ska rivas'; Norrtälje: 'Fasadritning som redovisar byggnaden eller fotografi'). Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Inget befintligt test ändras, tas bort eller skippas. kundguide_layout.py ändras inte. Övriga tre kommuners guider oförändrade. Eldstadens guide oförändrad.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under PD, PE, PF, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md, output/korningar/244/rapport.md och output/korningar/246/rapport.md först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII-Python/JS med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Commit aldrig en annan sessions ändringar; smutsig arbetskatalog eller opushade commits som inte är sessionens egna: STOPP. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## PD — baslinje
Kräv output/ko/247/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Skriv BASLINJE.

## PE — påminnelse om fasadfoton
När zip-filen saknar fasadfoton (inga N_Fasadfoto_*-filer) får guiden en punkt överst i rutan 'Bra att veta':
- 0162 Danderyd: 'Danderyd vill ha fotografier av byggnadens alla fasader. Du har inte laddat upp några foton — ladda upp dem i e-tjänsten tillsammans med handlingarna.'
- 0188 Norrtälje: 'Norrtälje vill ha en fasadritning eller fotografier av byggnaden. Du har inte laddat upp några foton — ladda upp dem i e-tjänsten tillsammans med handlingarna.'
Finns fasadfoton i zip: ingen påminnelse (fotona står redan i tabellen). Gäller både anmälan och lov. Övriga kommuner: ingen påminnelse.
Nya tester tests/test_guide_rivning_fasadfoton_248.py: 0162 och 0188 utan foton har texten; med ett foto saknas den; 0160, 0115, 0117 har den aldrig. Generera 0162 MENJA 6 lov utan foton och 0188 MARUM 8:32 anmälan med ett testfoto, visa sida 1 som PNG i output/korningar/248/ (läs och beskriv).
Nyckelord: fasader.

## PF — avslut
Hela sviten: starta 'bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_248.log 2>&1"' med Bash-verktygets run_in_background, vänta med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail på loggen tills slutraden finns. Mål 0 fel. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 248 ...' överst, 'Senast uppdaterad: 2026-10-22 (session 248)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 248 --bas <HEAD från PD> sist; rapporten även till output/korningar/248/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
