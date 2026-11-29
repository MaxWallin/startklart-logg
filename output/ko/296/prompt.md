Session 296 — Deploy av data: Rökrörsdiameter 150 mm för 11 Jøtul (tillverkarens mejlsvar) in i registret (Neon). Godkänd av Max i chatten 2026-10-27.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/296_rokror_jotul_11_in.md (4011 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Skrivning mot Neon bara med kommandot under WS, en gång, efter att WQ och WR är OK. Inga andra skrivningar mot Neon. Inget befintligt test ändras, tas bort eller skippas. Ingen deploy av kod, inga mejl, inga kommandon mot servern (inte heller läsande ssh), ingen webbhämtning. Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Hemligheter skrivs aldrig ut. Hela sviten med nohup + disown (run_in_background är spärrat) och sleep 500 + tail i förgrunden. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Kommando mot Neon:
WS:
python3 scripts/skriv_rokror_296.py --apply --bekrafta 11

Beteckningar:
WQ — baslinje och kontroll före
WR — skript med torrkörning
WS — skrivning och kontroll
WT — avslut

Nyckelord:
WQ: BASLINJE
WR: torrkorning
WS: rokror_diameter_mm
WT: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/296/rapport.md.
Rapportrad: WQ, WR, WS, WT
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
