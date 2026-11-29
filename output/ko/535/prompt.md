Session 535 — Regelexpert: jämför exempelritningarna med SS 32271 och pilotkommunernas ritningskrav (Max 13:35). Bara läsning.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/535_regelexpert_ss32271.md (2645 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar), aldrig git stash. sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern (ingen ssh), inget mot produktionen (startklart.ai), mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Ingen kod, inga tester, ingen data ändras; bara filer under output/. Hemligheter och pilotkoder skrivs aldrig ut. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Läs aldrig inloggningsuppgifter. Effektivt. Avsluta utan frågor.

Tillatna testandringar: inga

Beteckningar:
AER — jämförelse
AES — avslut

Nyckelord:
AER: jamforelse.md
AES: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/535/rapport.md.
Rapportrad: AER, AES
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
