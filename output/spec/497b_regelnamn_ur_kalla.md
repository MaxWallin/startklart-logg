# Session 497b — Rattning: 'NVI 3000' hardkodat i ny kod fran 496/496b (startklart/generators/fasadritning.py:360 och :707) — lases i stallet ur regelkallan. Dagtid pa main. Ingen deploy (deploy 498 efter granskning och Max besked).

Orsak: deploy 497 STOPP i YU — tests/test_regelgaranti_434.py::test_sparr1_inga_okanda_regelforekomster faller (fullt och vid omkorning): nya 'nvi 3000'-forekomster i fasadritning.py:360 och :707 saknas i data/regler/_sparrar/kanda_forekomster.json. Regelgarantin (Max 2026-11-06): ingen regeltext i koden. Ratt atgard ar INTE att utoka sparrlistan (kraver Max + 'Regeländring godkänd') utan att ta namnet ur samma kalla som den befintliga raden 'Krav enligt NVI 3000 (fall N): ...' redan anvander.

Las om den har filen efter varje kontextsammanfattning. Rapportera under YZ, ZA, exakt de och inga andra.

## Regler
- Som output/spec/496_cc_klamp_not_under_nock.md ## Regler (las den). data/regler (inklusive _sparrar), docs/regler och .claude/ rors inte. Den renderade texten i PDF:en ska vara EXAKT densamma som efter 496b (bara kallan for namnet andras).
- Tillatna testandringar: inga befintliga.

## YZ — rattning
git switch main, git pull --ff-only, HEAD = origin/main (ce2143b eller senare, 40 tecken). Kor tests/test_regelgaranti_434.py och visa felet. Visa hur den befintliga raden 'Krav enligt ... (fall N)' far sitt namn (startklart/rules/nvi3000.py / _parametrar() / data/regler/skorstenshojd_nvi3000.json). Andra fasadritning.py:360 och :707 (och alla andra nya forekomster fran 496/496b som testet pekar ut) sa att namnet hamtas fran samma kalla. Grep efter ovriga regelnamn/troskelvarden som strangar i diffen 888befc..HEAD for startklart/ (t.ex. '2,3', '25', 'fall 2') — redovisa och flytta till kallan om de ar hardkodade. Kor: tests/test_regelgaranti_434.py (ska vara gron), alla test_regelgaranti*/test_sparr* som finns, tests/test_not_under_nock_496.py, tests/test_not_layout_496b.py, tests/test_cc_samma_ui_pdf_496.py, test_docs_storlek. Jamfor PDF-texten for fall 2 och fall 3 fore/efter (pymupdf get_text): identisk.
Nyckelord: test_regelgaranti_434.

## ZA — avslut
STATUS.md '## Session 497b (2026-11-11) — Regelnamn ur kallan (regelgaranti)' overst, 'Senast uppdaterad: 2026-11-11 (session 497b)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 497b --bas <HEAD fran YZ, 40 tecken> sist; rapporten aven till output/korningar/497b/rapport.md. Skriv ordet granska.
Nyckelord: granska.
