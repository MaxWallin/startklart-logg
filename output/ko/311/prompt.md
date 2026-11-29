Session 311 — Kartläggning: vad planritningen för eldstad ska visa i de fem pilotkommunerna (bara läsning)
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/311_kartlaggning_planritning.md (3239 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT, inga systemändringar (ingen sudo). Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas. Hela sviten körs INTE; bara berörda testfiler + test_docs_storlek. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor. Ingen produktkod ändras. Ingen inloggning, inget BankID, inga formulär skickas; bara offentliga sidor via Python requests.

Beteckningar:
YT — hämta källor
YU — utdrag och bilder
YV — avslut

Nyckelord:
YT: kallor
YU: sammanstallning
YV: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/311/rapport.md.
Rapportrad: YT, YU, YV
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
