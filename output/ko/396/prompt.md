Session 396 — Fyra ändringar (Max 2026-11-04 17:10): Bygga nytt bort från startsidan, Ny invändig rökkanal = Kommer snart, Sovrum först på övervåningen, Hall bort ur rumsvalen (4 på en rad). Teständringar Godkänns.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/396_fyra_andringar.md (4922 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII i JS/Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Mot Neon bara SELECT. Teständringar bara i filerna nedan och bara för det beteende specen ändrar; inga tester tas bort eller skippas. Bara berörda testfiler körs, ingen hel svit. Ingen deploy, inget mot produktionen eller servern, inga mejl. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_396/. Commit och push utan fråga, avsluta utan frågor.
Tillatna testandringar: tests/test_frontend_klick.py, tests/test_fyra_andringar_396.py

Beteckningar:
JR — baslinje och startsidan
JS — rökkanal
JT — rumslistorna
JU — tester
JV — bilder och avslut

Nyckelord:
JR: BASLINJE
JS: rokkanal
JT: Sovrum
JU: Hall
JV: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/396/rapport.md.
Rapportrad: JR, JS, JT, JU, JV
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
