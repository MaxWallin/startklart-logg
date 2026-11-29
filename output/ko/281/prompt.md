Session 281 — Contura: invandigt rokrorsmatt for de 48 med bara utvandigt stosmatt. Lasning, ingen skrivning, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/281_contura_invandigt_rokror.md (3498 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Ren ASCII i Python, enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. Inget befintligt test andras, tas bort eller skippas, och sparrar kringgas aldrig. Ingen produktkod andras. Mot Neon bara SELECT. Mot internet bara GET mot contura.eu och assetstorecontura.nibe.se enligt specen. Stang aldrig av TLS-verifiering. Ingen deploy, inga mejl, inga kommandon mot servern. Anvand aldrig ScheduleWakeup eller Monitor; hela sviten med nohup + disown och sleep 500 + tail i forgrunden; avsluta aldrig turen medan nagot kor. Commit aldrig en annan sessions andringar. Hemligheter skrivs aldrig ut. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Fraga aldrig om deploy eller commit. Commit och push utan fraga, avsluta utan fragor.

Beteckningar:
UK — baslinje
UL — lasning och klassning
UM — avslut

Nyckelord:
UK: BASLINJE
UL: rokror_281.csv
UM: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/281/rapport.md.
Rapportrad: UK, UL, UM
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
