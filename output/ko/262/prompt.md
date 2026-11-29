Session 262 — Utredning: Chrome/Playwright på Macen når inte internet. Ingen deploy, inga anrop mot produktionen.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/262_chrome_internet_utredning.md (2987 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII i Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Ingen produktkod och inget befintligt test ändras. Stäng aldrig av TLS-verifiering. Ändra inga systeminställningar eller certifikat. Anrop bara mot example.com och google.com. Radera inget. Inga mejl, ingen deploy, inga kommandon mot servern. Använd aldrig ScheduleWakeup eller Monitor; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
RI — baslinje och mätning
RJ — prova varianter
RK — avslut

Nyckelord:
RI: BASLINJE
RJ: natprov
RK: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/262/rapport.md.
Rapportrad: RI, RJ, RK
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
