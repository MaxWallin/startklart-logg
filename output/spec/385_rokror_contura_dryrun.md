# Session 385 — Skript for Contura-150 som riktig rokrorsuppgift + DRY-RUN (ingen skrivning till Neon). Dagtid pa main. Ingen deploy, ingen UI-andring.

Max 2026-11-04: Contura bekraftar (inbox/dop/contura_svar_2026-11-04.md) att rokrorets innerdiameter ar 150 mm for ALLA Contura-modeller med 150 mm stos. Kartlaggning: output/spec/384_kartlaggning_resultat.md (avsnitt 'Forslag (dry-run)' och 'Session 385'). Denna session skriver skriptet och kor BARA --dry-run. --apply kors i en senare session 'Deploy av data' efter Max Godkanns.

Las om den har filen efter varje kontextsammanfattning. Rapportera under IG, IH, II, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, docs/ref/ko.md, output/spec/384_kartlaggning_resultat.md och scripts/skriv_rokror_210.py (mall) forst. All korning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. Mot Neon BARA SELECT: skriptet far inte kora --apply i denna session (kor du det: AVVIKELSE och STOPP). Inga befintliga tester andras. Ingen UI-, route- eller generatorandring. Ingen testsvit. Ingen deploy, inga mejl, inga kommandon mot startklart.ai eller servern. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fraga pa main. Avsluta utan fragor.

## IG — baslinje och urval
Krav output/ko/384/KLAR. git switch main, git pull --ff-only, HEAD = origin/main = 0cd1642d75012a568c984d4e9843fad411c8ed87 (visa alla 40 tecken). Baslinje enligt CLAUDE.md. SELECT (visa fragorna) for Contura, verifierade eldstader: urval A (flaggan endast_ytterdiameter och rokror_diameter_mm=150), urval B (rokror_diameter_mm saknas och stos_ytterdiameter_mm=150), urval C (allt ovrigt: rokror saknas och stos annat an 150 eller saknas). Antal per urval och lista modell | id | stos | flaggor | kalla. Summan A+B+C ska vara 192. Lista aven Contura-modeller med annat stosmatt (t.ex. 130) separat. Skriv URVAL.
Nyckelord: URVAL.

## IH — skript och tester
scripts/skriv_rokror_384.py analogt med skriv_rokror_210.py: --dry-run (standard) skriver per rad 'produkt_id | modell | fore | efter' och summan per urval; --apply kraver --bekrafta N dar N = A+B, annars avbryter med fel. Urval A: flaggan endast_ytterdiameter bort, kalla_falt.rokror_diameter_mm = 'Contura 2026-11-04', vardet 150 orort. Urval B: rokror_diameter_mm = 150 och samma kalla. Urval C orort. Bara varumarke Contura. En transaktion vid --apply. Nya tester i tests/test_skriv_rokror_384.py (utan Neon, med fejkade rader): urvalslogik A/B/C, --apply utan eller med fel --bekrafta avbryter, flaggan tas bort utan att andra flaggor forsvinner, kalla satts. Kor bara den nya testfilen och test_docs_storlek. Kor sedan python3 scripts/skriv_rokror_384.py --dry-run mot Neon och visa hela utdata. Skriv dryrun.
Nyckelord: dryrun.

## II — avslut
STATUS.md: '## Session 385 (2026-11-04) — Contura-rökrör 150 mm: skript och dry-run' overst, 'Senast uppdaterad: 2026-11-04 (session 385)', under 20000 byte, test_docs_storlek passerar. Commit + push main. python3 scripts/kontrollera_integritet.py (redovisa, ratta inte), spegla_docs.py, server stoppad. granska.py --session 385 --bas <HEAD fran IG, alla 40 tecken> sist; rapporten aven till output/korningar/385/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
