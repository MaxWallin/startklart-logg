Session 518 — Deploy av data: NVI 3000-namnen som på tillverkarens DoP ('NVI 3000', 'NVI 3000 Combi'), Max B-NVI-namn och B-NVI-Combi Godkänns 2026-11-13. Skrivning mot Neon, ingen koddeploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/518_deploy_data_nvi_namn.md (3857 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar), aldrig git stash. sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen koddeploy, inga mejl, inga kommandon mot servern (ingen ssh). Mot Neon: SELECT, och skrivning bara med kommandot under ACM, ordagrant, en gång. Ingen R2. Stäng aldrig av TLS-verifiering. Mot produktionen bara requests enligt ACM (ingen webbläsare); pilotkoden visas aldrig. data/regler, docs/regler, data/byggr, .claude och scripts/hooks rörs inte. Inga befintliga tester ändras utom enligt raden Tillatna testandringar. HELA SVITEN KÖRS INTE. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det, STOPP. Fel: redovisa, rätta inte. --dry-run ger inte exakt 2: STOPP före ACM. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer; läs aldrig inloggningsuppgifter; hänger git push: STOPP. Egna hjälpskript under output/e2e_prod_518/. Commit och push utan fråga, avsluta utan frågor.

Tillatna testandringar: tests/test_satt_kandidat_490c.py, tests/test_nvi_diameter_490e.py, tests/test_skriv_dop_489.py, tests/test_skorstenar_ofiltrerade_500.py, tests/test_skorstenslista_ofiltrerad_512.py — bara namnbytet enligt specen (Max 2026-11-13); ny fil tests/test_nvi_namn_518.py

Kommandon mot Neon:
ACM:
python3 scripts/nvi_namn_518.py --apply --bekrafta 2
Återställning (bara om kontrollen i ACM visar fel rader):
python3 scripts/nvi_namn_518.py --aterstall output/korningar/518/fore.json --bekrafta 2

Beteckningar:
ACL — baslinje, skript, torrkörning
ACM — skrivning och kontroll
ACN — avslut

Nyckelord:
ACL: BASLINJE
ACM: NVI 3000 Combi
ACN: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/518/rapport.md.
Rapportrad: ACL, ACM, ACN
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad, ingen koddeploy).
