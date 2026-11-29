Session 448 — Kartlaggning och utredning infor fem andringar fran Max (fasad, skorstenshojd, NVI-text, kontrollplan, LAHALL 12:9), ingen kodandring, ingen deploy
Loggkrav: ja
Tillatna testandringar: inga
Tillåtna teständringar: inga
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/448_kartlagg_fem_andringar.md (4336 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kodändring (static/, startklart/, data/, tests/, scripts/ rörs inte). Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Håll sessionen kort: Max veckogräns är nästan slut. Nekas ett verktyg: gå aldrig runt det via bash eller python, STOPP. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
RN — baslinje
RO — kartläggning A, B, C, E, F, G
RP — utredning D
RQ — avslut

Nyckelord:
RN: BASLINJE
RO: kartlaggning
RP: orsak
RQ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/448/rapport.md.
Rapportrad: RN, RO, RP, RQ
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
