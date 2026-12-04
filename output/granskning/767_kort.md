# Kort granskning session 767

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-12-03T18:11:49Z exit=1 ls /Users/max/StartKlart/output/granskningar/
- 2026-12-03T18:45:29Z exit=1 python3 -m pytest tests/test_pilotklart.py -q

## SVITEN
- 2026-12-03T18:44:43Z  21 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_sektion_regel_767.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BOK — Ny modul `startklart/rules/sektion.py`
Status: OK
## BOL — Exponering i `/api/actions/kommunkrav/{kod}`
Status: OK (ingen route-andring behovs i 767)
## BOM — Tester + full svit
Status: STOPP — pre-existing svitfel i `tests/test_pilotklart.py` (2 failed). Ingen commit, ingen push.
## BON — Avsnitt 9 i 766_design_sektion.md + commit/push
Status: EJ KÖRD (BOM STOPP blockerar commit/push)

## FORSLAG
- Ratta `tests/test_pilotklart.py::test_matris_har_alla_fem_kommuner` och `::test_matris_obligatoriska_nycklar` sa att sviten blir gron pa main — forslag:
- Uppdatera forvantat set till `{'0115','0117','0160','0162','0188','0123','0163','0186','2321','2380','2580','0184','0380','0183','0139','0187','0191','0114','0127','0138'}`.
- Lagg nycklarna `etjanst_falt_med_id`, `fasad_rokkanal_typer`, `fasad_paverkas_invandig`, `bilagor_format`, `bilagor_n_falt`, `fasad_check` for `0127` i MATRIS (eller undanta 0127/0138 i `test_matris_obligatoriska_nycklar` eftersom bada ar markerade "ej pilot" / "ej valbara" enligt commit-meddelandet 765b och 757).
- Nar ovanstaende ar atgardat i egen session, kor om 767 — alla 767-andringar ligger kvar pa disken (otracked) och kan committas direkt.
- Session BB (nasta i ritmotor-saran) tar beslut om befintlig rokkanal-returen (None) racker, eller om befintlig med `ny_rokkanal_i_befintlig` etc. ska hanteras — just nu returnerar `sektionsritning_niva` None for `'befintlig'` utan att konsultera byggr-faltet.
- Overvag att extrahera `_byggr_falt` fran `rules/fasad.py` och `rules/sektion.py` till en gemensam hjalpfil (t.ex. `rules/byggr_falt.py`) nar sektion.py bevisats stabil — undviker duplikationen av byggr-las-logiken. Ingen bradska; bada funktionerna ar sma.
