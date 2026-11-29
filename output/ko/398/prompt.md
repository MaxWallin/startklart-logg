Session 398 — Testrättning efter STOPP i deploy 397: tre rökrörstester använder i51 (fick 150 mm i 392) och startsidans test väntar fem Kommer snart-kort (Bygga nytt borttaget, Max 17:10). Teständringar Godkänns (Max frågor 7 och 10, kvällens fyra ändringar).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/398_testrattning_397.md (3506 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Bara de fyra testfunktionerna i specen ändras, med Edit-verktyget; ingen produktkod. Mot Neon bara SELECT. Ingen hel svit, ingen deploy, inget mot produktionen eller servern, inga mejl. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan något kör. Commit och push utan fråga, avsluta utan frågor.
Tillatna testandringar: tests/test_faktaruta_rokror_387.py, tests/test_rokror_stos150_282.py, tests/test_rokror_forifyllning_211.py, tests/test_startsida_198.py

Beteckningar:
KB — baslinje och grep
KC — rättning
KD — avslut

Nyckelord:
KB: BASLINJE
KC: i51
KD: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/398/rapport.md.
Rapportrad: KB, KC, KD
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
