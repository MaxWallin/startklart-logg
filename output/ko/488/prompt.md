Session 488 — Skydd + verktyg: robots.txt, CORS bara startklart.ai, sviten fas B med test_samtidighet_476 seriellt. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/488_robots_cors_fasb_seriell.md (3193 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler, docs/regler och data/byggr rörs inte. Montörsflödet (KUNDFLODE=0) oförändrat. Payload och e-tjänstfält oförändrade. Inga befintliga tester ändras, tas bort eller skippas. pytest tests/ förbjudet; scripts/svit.sh bara med SVIT_FILER enligt XG. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i VGL) och döda inga git- eller credential-processer. Effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Tillatna testandringar: inga befintliga; ny fil tests/test_robots_cors_488.py

Beteckningar:
XE — baslinje
XF — robots.txt och CORS
XG — fas B seriellt, avslut

Nyckelord:
XE: BASLINJE
XF: robots
XG: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/488/rapport.md.
Rapportrad: XE, XF, XG
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
