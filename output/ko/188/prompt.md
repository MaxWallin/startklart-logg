Session 188 — Utredning: mått om den valda eldstaden med god täckning. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/188_eldstad_matt_tackning.md (3072 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Ingen kod i appen ändras (bara nytt skript i scripts/ och docs). Inget test ändras. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
GA — läget
GB — täckning per mått
GC — förslag och avslut

Nyckelord:
GA: BASLINJE
GB: jsonb_object_keys
GC: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/188/rapport.md.
Rapportrad: GA, GB, GC
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
