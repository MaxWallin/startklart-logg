Session 414 — A-punkt- och cc-raderna i fasadsteget (steg 4) + kontroll av NVI-rad och stavning i ritningarna, tester, ingen deploy
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/414_steg4_apunkt_cc_rader.md (4292 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Inga befintliga tester ändras, tas bort eller skippas. HELA SVITEN KÖRS INTE, inte heller seriellt (pytest tests/ är förbjudet), inte scripts/svit.sh. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
ML — baslinje och kartläggning
MM — raderna i steg 4
MN — tester och ritningskontroll
MO — bilder och avslut

Nyckelord:
ML: BASLINJE
MM: A-punkt
MN: cc
MO: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/414/rapport.md.
Rapportrad: ML, MM, MN, MO
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
