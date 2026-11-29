# Session 514 — Tva tester till 512c:s beteende (Max 2026-11-12 Godkänns). Pa main. Ingen deploy (deploy 515 efter granskning).

Bakgrund: deploy 513 STOPP i ABU (output/korningar/513/rapport.md): 2 tester foll och foll igen:
1. tests/test_dold_produkt.py::test_skorsten_modeller_sql_har_dold_filter — soker strangen "NOT (specs ? 'dold')"; 512c:s SQL har tabellalias: "NOT (p.specs ? 'dold')". Samma filter, annan strang.
2. tests/test_skorsten_ren_473.py::test_efter_registerval_inga_manuella_falt — forvantar att DoP-uppladdningen (#sk-dop-sec) ar synlig efter val ur registret; sedan 512c doljs den nar modellen har DoP i registret (has_dop), eftersom DoP:en da hamtas automatiskt.

Las om den har filen efter varje kontextsammanfattning. Rapportera under ABZ, ACA, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Ingen kod i startklart/ eller static/ andras.
- Tillatna testandringar (Max 2026-11-12): (1) test_dold_produkt.py: assert godtar filtret med eller utan tabellalias (t.ex. regex r"NOT \((p\.)?specs \? 'dold'\)") — filtret maste fortfarande finnas; (2) test_skorsten_ren_473.py::test_efter_registerval_inga_manuella_falt: for modell med has_dop true forvantas dop_sec 'dold'; lagg till ett testfall (eller parametrisering) som visar att for modell med has_dop false ar dop_sec 'synlig'. Inget annat i filerna andras.

## ABZ — andring och test
git switch main, git pull --ff-only, HEAD = origin/main (119c25d eller senare, 40 tecken). grep -rn "specs ? 'dold'" tests/ och redovisa ovriga traffar (andra tester som kan ga sonder pa samma satt: lista, andra inte). Andra enligt Regler. Kor tests/test_dold_produkt.py (standardserver), tests/test_skorsten_ren_473.py (KUNDFLODE=1 och standard), tests/test_skorstenslista_ofiltrerad_512.py och test_skorstenar_ofiltrerade_500.py (KUNDFLODE=1), test_frontend_kontrakt, test_docs_storlek. 0 failed, inga nya skipped.
Nyckelord: has_dop.

## ACA — avslut
STATUS.md '## Session 514 (2026-11-12) — Tester efter 512c' overst, 'Senast uppdaterad: 2026-11-12 (session 514)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 514 --bas <HEAD fran ABZ, 40 tecken> sist; rapporten aven till output/korningar/514/rapport.md. Skriv ordet granska.
Nyckelord: granska.
