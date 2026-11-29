# Kort granskning session 225

## COMMITS
968007b data(session225): rokrorsdiameter for 24 Jotul (22x150, 2x125 F 602 ECO) inlast i registret

## FALLNA KOMMANDON
- 2026-10-20T16:11:17Z exit=4 python3 -m pytest tests/test_\[a-d\]\*.py -q
- 2026-10-20T16:13:12Z exit=1 bash -c python3 -m pytest tests/test_\[e-f\]\*.py -q
- 2026-10-20T16:15:06Z exit=1 bash -c python3 -m pytest tests/test_\[e-f\]\*.py -q
- 2026-10-20T16:17:07Z exit=1 python3 -m pytest tests/test_e2e_prod_kommun.py tests/test_eldgen_retry_176.py tests/test_fasad_forhandsvisning.py tests
- 2026-10-20T16:21:58Z exit=1 python3 -m pytest tests/test_fasad_steg2.py::test_korten_och_aria_pressed_vaxlar tests/test_fasad_steg2.py::test_kundflo
- 2026-10-20T16:23:29Z exit=1 python3 -m pytest tests/test_fasadritning_vy138.py tests/test_frontend_klick.py tests/test_frontend_m2_m3.py tests/test_
- 2026-10-20T16:30:21Z exit=1 bash -c python3 -m pytest tests/test_\[g-l\]\*.py -q
- 2026-10-20T16:46:51Z exit=127 wait %1
- 2026-10-20T16:47:54Z exit=1 python3 -m pytest tests/test_mejl_h8.py::test_h8c_mejl_skicka_mockat_200 tests/test_mejl_ui.py::test_ui_c_mejl_sec_synli
- 2026-10-20T16:51:01Z exit=2 bash -c python3 -m pytest tests/test_\[s\]\*.py -q
- 2026-10-20T16:51:37Z exit=2 bash -c python3 -m pytest tests/test_\[s\]\*.py -q --ignore=tests/test_slutbesked.py --ignore=tests/test_sparr_saknad_m2
- 2026-10-20T16:53:40Z exit=1 python3 -m pytest tests/test_skapa_permeter_rader.py tests/test_stada_modellnamn.py -q
- 2026-10-20T16:53:46Z exit=1 python3 -m pytest tests/test_skapa_permeter_rader.py -q
- 2026-10-20T16:53:48Z exit=1 python3 -m pytest tests/test_stada_modellnamn.py -q
- 2026-10-20T16:54:01Z exit=141 git log --oneline --all
- 2026-10-20T16:55:21Z exit=2 bash -c python3 -m pytest tests/test_sparr_saknad_m2m3.py tests/test_sparra_kommando.py tests/test_sparra_tester.py test
- 2026-10-20T16:56:41Z exit=1 bash -c python3 -m pytest tests/test_steg3_ingen_nocklinje_185.py tests/test_steg3_nara_yttervagg.py tests/test_stegmata
- 2026-10-20T16:57:34Z exit=1 python3 -m pytest tests/test_steg3_ingen_nocklinje_185.py tests/test_steg3_nara_yttervagg.py tests/test_stegmatare_rokka
- 2026-10-20T17:12:24Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_skriv_rokror_225.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## LN — baslinje och kontroll före
Status: OK. Nyckelord: BASLINJE.
## LO — skript med torrkörning
Status: OK. Nyckelord: torrkörning.
## LP — skrivning och kontroll
Status: OK. Nyckelord: rokror_diameter_mm.
## LQ — avslut
Status: OK. Nyckelord: granska.

## FORSLAG
1. Lagg till scripts/kor_svit.py som pre-importerar playwright.sync_api + startklart.db + startklart.storage + startklart.dop.parser innan pytest.main() — upprepat fran session 223.
2. test_stada_modellnamn.py:18 och test_skapa_permeter_rader.py:20 anvander sys.modules.setdefault('startklart.db', _dummy_db) — flytta till pytest-fixture sa sys.modules inte poisonas.
3. Stada scripts/kontroll_rokror_213.py — osparad sedan session 213 (upprepat fran session 222-224).
