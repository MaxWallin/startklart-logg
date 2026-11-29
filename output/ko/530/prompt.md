Session 530 — Exempelbilaga planritning med innervägg (Lahäll 12:9) + kontroll av riktningen 'framför'. Bara lokalt.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/530_exempel_innervagg.md (2312 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar), aldrig git stash. sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern (ingen ssh), inget mot produktionen (startklart.ai), mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Ingen kod, inga tester, ingen data ändras; bara filer under output/. Hemligheter och pilotkoder skrivs aldrig ut. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Läs aldrig inloggningsuppgifter. Effektivt. Avsluta utan frågor.

Tillatna testandringar: inga

Beteckningar:
AEB — riktning och exempel
AEC — avslut

Nyckelord:
AEB: exempel_530
AEC: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/530/rapport.md.
Rapportrad: AEB, AEC
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
