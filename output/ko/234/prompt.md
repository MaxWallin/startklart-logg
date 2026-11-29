Session 234 — Deploy av data: Rökrörsdiameter för 29 Jøtul (ur rokror_232.csv) in i registret (Neon). Godkänd av Max i chatten 2026-10-21 08:25.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/234_rokror_jotul_29_in.md (4159 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Skrivning mot Neon bara med kommandot under NC, en gång, efter att NA och NB är OK. Inga andra skrivningar mot Neon. Inget befintligt test ändras. Ingen deploy av kod, inga mejl, inga kommandon mot servern (inte heller läsande ssh), ingen webbhämtning. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; vänta med sleep 500 + tail i förgrunden och avsluta aldrig turen medan något kör. Commit aldrig en annan sessions ändringar; opushade commits som inte är sessionens egna: STOPP. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Kommando mot Neon:
NC:
python3 scripts/skriv_rokror_234.py --apply --bekrafta 29

Beteckningar:
NA — baslinje och kontroll före
NB — skript med torrkörning
NC — skrivning och kontroll
ND — avslut

Nyckelord:
NA: BASLINJE
NB: torrkörning
NC: rokror_diameter_mm
ND: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/234/rapport.md.
Rapportrad: NA, NB, NC, ND
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
