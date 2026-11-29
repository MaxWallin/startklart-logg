# Session 167 — Skorstenens bas i långsidevyn

Claudes beslut inom godkänd riktning (Justering 7, Max 2026-10-16). Körs på main efter 166. Ingen deploy.

Granskning av 166 (output/e2e_166/pulpettak_b_lang_zoom.png, sadeltak_b.png): nocklinjen döljs nu bakom skorstenen, men skorstenens två sidolinjer slutar fritt inne i takytan utan avslut. Det ser ut som två hängande streck. På en riktig fasadritning syns skorstenens möte med takfallet som en vågrät linje i långsidevyn.

## CS — Baslinje
Hela sviten med bash scripts/k.sh. Förväntat 2208 passed 1 skipped. Skriv BASLINJE.

## CT — Bas på skorstenen i långsidevyn
- I _rita_vy_langsida (startklart/generators/fasadritning.py): när skorstenen står på ett lutande takfall (sk_bot under nocken, inte utanpåliggande, inte platt tak) ritas en vågrät linje mellan skorstenens två sidolinjer på höjden sk_bot, samma linjebredd som skorstenen och samma zorder som sidolinjerna.
- Står skorstenen i nocken (sk_bot == nock) eller är taket platt: oförändrat.
- Gavelvyn ändras inte.
- Utöka inte de befintliga testerna; lägg ett nytt test i en ny testfil som kontrollerar att basen finns när sk_bot < nock och saknas när sk_bot == nock. Testet i 166 som säger 'ingen linje under sk_bot' ska fortsätta passera (basen ligger PÅ sk_bot).
Nyckelord: sk_bot.

## CU — Bevis
Kör scripts/e2e_166.py igen (LAHÄLL 12:9, KUNDFLODE=1, samma placeringar) med utkatalog output/e2e_167/. Bilder: sadeltak_b.png, pulpettak_b.png, sadeltak_a.png, platt_b.png, sadeltak_b_lang_zoom.png, pulpettak_b_lang_zoom.png. Spara placering.txt. Inga påhittade mått.
Nyckelord: KUNDFLODE.

## CV — Svit och avslut
- Hela sviten. 2208 passed eller fler, inga nya fel. Inget befintligt test ändras.
- Commit 1 (kod) och push, commit 2 'docs: uppdatera CLAUDE.md och STATUS.md' och push. STATUS.md: 163–167 ej deployade.
- Kopiera STATUS.md och CLAUDE.md till output/docs/.
- granska.py sist, rapporten efter. Skriv ordet granska.
