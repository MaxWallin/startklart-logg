Session 440 — CLAUDE.md under 12 000 byte och skills från 438 införs, tester, ingen deploy
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/440c_claude_md_skills_inforande.md (3366 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Ingen produktkod, inga befintliga tester ändras. Nekas ett verktyg: gå aldrig runt det via bash eller python, STOPP — enda undantaget är kopieringen av output/utkast_438/skills till .claude/skills som Max godkänt 2026-11-07 10:45 (se specen). HELA SVITEN KÖRS INTE, inte heller seriellt (pytest tests/ är förbjudet), inte scripts/svit.sh. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
QK — baslinje
QL — införande
QM — prov och avslut

Nyckelord:
QK: BASLINJE
QL: skills
QM: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/440/rapport.md.
Rapportrad: QK, QL, QM
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
