Session 432 — Rätt lagrum i eldstads- och rivningsflödet mot hämtad lagtext, in i regelregistret, tester, ingen deploy
Loggkrav: ja
Regeländring godkänd: pbf_6_1_anmalan_eldstad, pbl_9_34_grans, pbf_6_1_anmalan_rivning, _kanda_forekomster
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/432b_lagrum_eldstad_rivning.md (4402 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Inga befintliga tester ändras, tas bort eller skippas. HELA SVITEN KÖRS INTE, inte heller seriellt (pytest tests/ är förbjudet), inte scripts/svit.sh. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
PJ — baslinje och kartläggning
PK — register och kod
PL — tester, bilder och avslut

Nyckelord:
PJ: BASLINJE
PK: lagrum
PL: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/432/rapport.md.
Rapportrad: PJ, PK, PL
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
