Session 464 — Kartläggning (ingen kodändring) av flödet Ny invändig rökkanal: vad användaren fyller i, vad som finns i register och vad som används var, med förbättringsförslag. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/464_kartlagg_invandig_rokkanal.md (3738 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod, inga tester och inga data ändras — bara resultatfilen, output/e2e_464/ och STATUS.md. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP. Varje påstående med fil:rad. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Max veckogräns är nästan slut: effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
TT — baslinje
TU — genomgång steg för steg
TV — förslag, avslut

Nyckelord:
TT: BASLINJE
TU: tabell
TV: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/464/rapport.md.
Rapportrad: TT, TU, TV
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
