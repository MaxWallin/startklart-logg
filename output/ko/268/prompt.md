Session 268 — Grå karta: ljusgrå bakgrund i situationsplanen, ihopslagning av gra/2026-10-24 med main och anpassning av 9 tester. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/268_gra_bakgrund_ihopslagning.md (4552 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII i JS/Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Stäng aldrig av TLS-verifiering. Radera inget. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande), mot Neon bara SELECT. Använd aldrig ScheduleWakeup eller Monitor; hela sviten alltid med nohup + disown och sleep 500 + tail i förgrunden, aldrig sviten i förgrunden; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Commit aldrig en annan sessions ändringar utom grenen gra/2026-10-24 enligt specen. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Tillatna testandringar: tests/test_karta_byggnader_255.py (3 tester), tests/test_rivning_karta_236.py::test_rivning_kartsteg_laddar_utan_osm, tests/test_rivning_karta_238.py (2 tester), tests/test_rivning_karttext_260.py (2 tester), tests/test_rivning_pilot_laddning_257.py::test_laddning_syns_och_doljs_vid_load (Max Godkänns 2026-10-24 14:10; standard grått, flygbild prövas med KARTBAKGRUND=flygbild)

Beteckningar:
SF — baslinje
SG — ljusgrå bakgrund
SH — ihopslagning och tester
SI — avslut

Nyckelord:
SF: BASLINJE
SG: F3F4F6
SH: merge
SI: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/268/rapport.md.
Rapportrad: SF, SG, SH, SI
Sist i rapporten: HEAD lokalt, origin/main och grenen (VPS ej kontrollerad).
