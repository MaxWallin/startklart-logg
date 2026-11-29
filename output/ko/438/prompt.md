Session 438 — CLAUDE.md och skills: kartläggning och utkast i output/utkast_438/, ingen ändring i CLAUDE.md eller .claude/, ingen deploy
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/438_claude_md_skills_utkast.md (3596 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Ändra inte CLAUDE.md, inget under .claude/, ingen kod och inga tester; bara nya filer under output/utkast_438/ och STATUS.md. Nekas ett verktyg: gå aldrig runt det via bash eller python, STOPP. HELA SVITEN KÖRS INTE, inte heller seriellt (pytest tests/ är förbjudet), inte scripts/svit.sh. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
QD — baslinje och kartläggning
QE — utkast
QF — prov och avslut

Nyckelord:
QD: BASLINJE
QE: SKILL.md
QF: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/438/rapport.md.
Rapportrad: QD, QE, QF
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
