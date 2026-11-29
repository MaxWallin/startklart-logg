Session 387 — Rökrörsdiametern i eldstadens faktaruta, raden med anslutningsstos + Justera och stosledtexten bort, Schiedel bort ur eldstadslistan. Max 2026-11-04 (frågor 6-8, teständringar Godkänns).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/387_rokror_faktaruta.md (5281 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII i JS/Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Mot Neon bara SELECT. Teständringar bara i filerna nedan och bara för det beteende specen ändrar; inga tester tas bort eller skippas. Bara berörda testfiler körs, ingen hel svit. Ingen deploy, inget mot produktionen eller servern, inga mejl. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_387/. Commit och push utan fråga, avsluta utan frågor.
Tillatna testandringar: tests/test_rokror_stos150_282.py, tests/test_rokror_forifyllning_211.py, tests/test_stosledtext_219.py, tests/test_rokror_alternativ_297.py, tests/test_ordning_steg3_284.py, tests/test_max_justeringar_273.py, tests/test_rokror_0188_353.py, tests/test_frontend_eldstad_behavior.py, tests/test_faktaruta_rokror_387.py

Beteckningar:
IM — baslinje
IN — faktaruta och sektionen
IO — Schiedel och tester
IP — bilder och avslut

Nyckelord:
IM: BASLINJE
IN: faktaruta
IO: Schiedel
IP: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/387/rapport.md.
Rapportrad: IM, IN, IO, IP
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
