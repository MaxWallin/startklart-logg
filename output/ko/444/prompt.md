Session 444 — StartKlart OS: kvalitetspass för kunskapsindexet docs/os/, ingen produktkod, ingen deploy
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/444_os_index_kvalitetspass.md (3625 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Bara docs/os/, ett nytt test, output/os_444/ och STATUS.md; inga befintliga tester ändras. Inga personuppgifter eller hemligheter i docs/os/. Nekas ett verktyg: gå aldrig runt det via bash eller python, STOPP. HELA SVITEN KÖRS INTE, inte heller seriellt (pytest tests/ är förbjudet), inte scripts/svit.sh. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
RH — baslinje och metod
RI — kvalitetspass
RJ — prov och avslut

Nyckelord:
RH: BASLINJE
RI: kallkontroll
RJ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/444/rapport.md.
Rapportrad: RH, RI, RJ
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
