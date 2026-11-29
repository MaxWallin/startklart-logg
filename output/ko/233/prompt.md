Session 233 — Utredning och rättning av systematiska testfel efter 227-230. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/233_testfel_227_230.md (3750 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Ingen ändring i DB eller data/byggr/*.json. Inget befintligt test ändras (testerna från 227-230 bara enligt specen). Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT, ingen webbhämtning. ScheduleWakeup och Monitor-väntan avslutar sessionen; vänta med sleep 500 + tail i förgrunden. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
MW — baslinje
MX — hitta orsaken
MY — rättning
MZ — avslut

Nyckelord:
MW: BASLINJE
MX: bisect
MY: rättning
MZ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/233/rapport.md.
Rapportrad: MW, MX, MY, MZ
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
