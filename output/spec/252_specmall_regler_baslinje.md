# Session 252 — Specmallen: tre nya regler + baslinje.py med tydligare fel. Ingen deploy.

Claudes beslut (inom gränsen: verktyg, kön och dokument) efter granskningen 2026-10-22: 247 stängde av TLS-verifiering och POST:ade direkt mot produktionens API, 245 körde en raderande gallring utan att specen bad om det, och baslinje.py utan --head har fallit i 243, 244 och 246. Ingen produktkod (startklart/, static/, data/) ändras. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Inget befintligt test ändras, tas bort eller skippas.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under PS, PT, PU, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md, docs/ref/ko.md och scripts/baslinje.py först. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Stäng aldrig av TLS-verifiering. Radera inget. Commit aldrig en annan sessions ändringar; smutsig arbetskatalog eller opushade commits som inte är sessionens egna: STOPP. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.
Hela sviten: `python3 -m pytest tests/ -q -n 4 --dist=loadfile` (via `bash scripts/svit.sh <NNN>` som startar med `nohup` + `disown` och skriver till `/tmp/svit_<NNN>.log`).

## PS — baslinje
Kräv output/ko/250/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Skriv BASLINJE.

## PT — specmall och baslinje.py
1. docs/ref/ko.md, avsnittet om specmallen: lägg till tre regler som ska stå i varje spec och prompt: (a) 'Stäng aldrig av TLS-verifiering (ingen CERT_NONE, verify=False eller curl -k).' (b) 'Mot produktionen bara de anrop specen räknar upp; inga direkta API-anrop utöver dem.' (c) 'Radera eller gallra inget som specen inte uttryckligen nämner.' CLAUDE.md får högst en kort hänvisningsrad (under 30000 byte).
2. scripts/baslinje.py: körs utan --head ska den använda git rev-parse HEAD som standard och skriva vilken sha den använde (157 förslag 2 / 243 förslag 3). Befintligt beteende med --head oförändrat. Nytt test tests/test_baslinje_head_252.py: utan --head används HEAD; med --head används angiven sha.
Nyckelord: CERT_NONE.

## PU — avslut
Hela sviten: starta 'bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_252.log 2>&1"' med Bash-verktygets run_in_background, vänta med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail på loggen tills slutraden finns. Mål 0 fel; ett test som faller och går vid isolerad omkörning redovisas som AVVIKELSE (instabilt) med namnet. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 252 ...' överst, 'Senast uppdaterad: 2026-10-23 (session 252)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 252 --bas <HEAD från PS> sist; rapporten även till output/korningar/252/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
