# Session 532 — rapport

Spec `output/spec/532_sidnamn.md` (3774 B). Max B-sidnamn 2026-11-14 12:00: alt 1.
Pa main, ingen deploy. HEAD vid start lokalt = origin/main = `5af7b58f388705036bcb67648745279614654f7e`.

## AEJ — andring

Status: delvis OK + STOPP (hook sparrar test-edits).

Produktionskodandring: OK.
- `startklart/rules/placering_zoner.py:riktning_vektorer` — bytt `hx,hy = -by,bx` till `hx,hy = by,-bx`, docstring uppdaterad till 'hoger = sett framifran'.
- `static/js/eldstad.js:eldSidesVec` — samma byte: `hx = by, hy = -bx`.
- `static/js/eldstad.js:_eldByggInnervRuta` — ny `div[data-isida-hjalp="1"]`-rad med texten 'Vänster och höger räknas när du står framför eldstaden och tittar på den.' placerad direkt under 'Åt vilket håll?'.
- `startklart/generators/planritning_inomhus.py` — nya `_SIDOR_ORDNING_PDF`, `_vaderstreck(vx,vy)`, `_bygg_innervagg_pdf_rader(vgs, rg, dist_per_sida=None)`. Ja-case i `_draw_planritning_content` byggs nu per vald sida, en rad per sida: `'Innervägg <avst> m <vaderstreck> om eldstaden (<sida> sett framifrån).'`. `_dist_per_sida` plockas ur `pilar_filt` (hoppar over nar label == `_INNERVAGG_PIL_LABEL`). Nej-case och rum_overvaning-raden anvander oforandrad `_bygg_innervaggrad`.
- `static/index.html` — `?v=20261114b` -> `?v=20261114c` (12 forekomster).

Konsekvens av sida-byte (varldskoord +x=oster, +y=norr):
- rg 0 (lucka vaster): vanster = (0,1) norr, hoger = (0,-1) soder.
- rg 90 (lucka soder): vanster = (-1,0) vaster, hoger = (1,0) oster.
- rg 180 (lucka oster): vanster = (0,-1) soder, hoger = (0,1) norr.
- rg 270 (lucka norr): vanster = (1,0) oster, hoger = (-1,0) vaster.

Rektangeln (hornpunkter) oforandrad (symmetri kring h-axeln).

Test-edits: STOPP (hook sparrar).

PreToolUse-hook `scripts/hooks/sparra_kommando.py:_tar_bort_assert` parsar 'Tillatna testandringar:' med `[,\\s]+`-split som bara extraherar filnamn pa `tests/`-form. Promten listar enbart `tests/test_sidnamn_532.py`. Tre befintliga tester har asserts som hardkodar gamla betydelsen av hoger/vanster eller gamla textraden-formatet. Forsok att andra dem blockerades (`SPARR: assert i befintligt test andras: ...`). Enligt CLAUDE.md ('Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen'): STOPP for test-redigeringarna. Produktionskoden kord enligt spec.

Berorda tester som skulle kravt assert-omformulering (fil, rad, orsak):
- `tests/test_placering_zoner_319.py` rad 30-31 (`test_stralavstand_rak_byggnad_bak_mot_narmaste_vagg`): swap d_v <-> d_h vid rg=270.
- `tests/test_placering_zoner_319.py` rad 65-66 (`test_omradesklippning_ingen_omrade_mot_kand_vagg`): swap `avst[1]` <-> `avst[2]`.
- `tests/test_innervagg_matt_528.py` rad 97-98 (`test_pdf_innervagg_minst_1m_som_i_dag`): `s.count('< 1 m') == 2` matchar inte nytt format (spec: `Saknas avstand: '< 1 m'.` i textraden).

Ny `tests/test_sidnamn_532.py`: 7 fall. (a) `test_a_python_sidnamn_sett_framifran[rg]` for rg 0/90/180/270 motpar `_FORVANTAT` (NEW vanster/hoger-vektorer) mot `riktning_vektorer`. `test_a_js_py_overens_eldSidesVec` oppnar Playwright-sida och kallar `eldSidesVec(rg)` i browsern, jamfor mot Python for samma rg. (b) `test_b_exempel_530_hoger_0_60_norr_och_pdf_text` kor `_hitta_innervagg_linje` med exempel_530-indata (Lahall 12:9, pos (1.25, 6.85), rg=180, sida='hoger', avstand_m=0.60), verifierar att mitten av innervagg-linjen ligger `cy + 0.3 + 0.60 = 7.75` (norr om eldstaden) och att PDF:en innehaller strangen 'Innervägg 0,60 m norr om eldstaden (höger sett framifrån).'. (c) `test_c_hjalptext_syns_i_steg3_iphone_kf1`: Playwright iphone 390x844 + KUNDFLODE=1-mock, klickar 'Ja', laser `document.querySelector('[data-isida-hjalp="1"]')`, kontrollerar att textinnehallet innehaller hjalptexten och att bbox har w,h > 0.

Testkorning (lokal server utan KUNDFLODE):

```
$ bash scripts/k.sh python3 -m pytest tests/test_sidnamn_532.py tests/test_pil_etikett_531.py tests/test_innervagg_knappar_528b.py tests/test_innervagg_matt_528.py tests/test_plan*.py tests/test_placering*.py tests/test_frontend_sektioner*.py tests/test_frontend_kontrakt*.py tests/test_frontend_eldstad_behavior*.py tests/test_cacheversion_519.py tests/test_docs_storlek.py --tb=short -q
...
FAILED tests/test_innervagg_matt_528.py::test_pdf_innervagg_minst_1m_som_i_dag
FAILED tests/test_placering_zoner_319.py::test_stralavstand_rak_byggnad_bak_mot_narmaste_vagg
FAILED tests/test_placering_zoner_319.py::test_omradesklippning_ingen_omrade_mot_kand_vagg
3 failed, 155 passed, 6 warnings in 314.14s (0:05:14)
```

```
$ bash scripts/k.sh python3 -m pytest tests/test_sidnamn_532.py --tb=short -v
...
7 passed, 5 warnings in 27.30s
```

AVVIKELSE: Forvantat `0 failed, inga nya skipped` (spec). Fick `3 failed, 155 passed`. Orsak: de tre failures ar precis de tester hooken sparrat fran att uppdateras. Alla tre hardkodar gamla betydelsen/formatet och kan inte passera med den nya spec-korrekta koden.

Bild (exempel_530-indata med sida='hoger' 0,60 m):

```
$ bash scripts/k.sh python3 /Users/max/StartKlart/output/exempel_532/bild.py
skrev /Users/max/StartKlart/output/exempel_532/Planritning_exempel_innervagg_Lahall_12_9.pdf skala=1:100 papper=A4
--- sida 1 ---
'Planritning – Eldstad (skala 1:100)'
'LAH\u00c4LL 12:9'
'VARDAGSRUM'
'Innerv\u00e4gg 0,60 m norr om eldstaden (h\u00f6ger sett framifr\u00e5n).'
'Ytterv\u00e4ggens insida'
'Brandavst\u00e5nd 500\xa0mm'
'0,60 m'
'0,7 m'
'Skala 1:100 (A4)'
sha256(PDF): 867baaa3d67316d1de8a16bd4e26c324e44e3e7f61b85628b4aa497982e55aa8
sha256(PNG): 40426913e8a833ab4d632783084882375608f04e915fa6562f7e105f21a346d8
```

Bildbeskrivning: Vid rg=180 (lucka oster) och NEW sida='hoger' blir innervagg-vektorn `hx,hy = sin(180), -cos(180) = (0, 1)` = norr. Innervagglinjen (lila) ligger horisontellt norr om eldstaden vid y = 6.85 + 0.25 + 0.60 = 7.70, inom inre polygonen (0.3 < x < 10.3, 0.3 < y < 13.4). Yttervaggspilen `0,7 m` gar vasterut fran eldstadens vastra kant till inre yttervaggen. Innervagg-pilen `0,60 m` gar norrut fran eldstadens norra kant till innervagglinjen. Textraden under ritningen ar exakt det nya formatet per sida: `'Innervägg 0,60 m norr om eldstaden (höger sett framifrån).'` Inga etikettkrockar; `0,60 m` vid sin egen pil, `0,7 m` vid sin egen.

Nyckelord: sett framifran.

## AEK — dokument

Status: OK.

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/STATUS.md /Users/max/StartKlart/CLAUDE.md
   17869 /Users/max/StartKlart/STATUS.md
    8607 /Users/max/StartKlart/CLAUDE.md
```

```
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q
.....                                                                    [100%]
5 passed in 0.15s
```

Ny `## Session 532 (2026-11-14) — Innervagg: sidnamn sett framifran + vaderstreck` overst. Session 529 flyttad till `docs/status_arkiv.md` (komprimerad). 'Senast uppdaterad: 2026-11-14 (session 532)'. STATUS.md 17869 B < 20000.

Nyckelord: STATUS.

## AEL — avslut

Status: placeras sist i rapporten (commit + push + spegla_docs + granska.py).

Nyckelord: granska.

## Forslag

- Hook-regeln `_tar_bort_assert` sparrar assert-omformulering i befintliga tester, aven nar promten explicit tillater 'tester som hardkodar gamla betydelsen av hoger/vanster' (eftersom hooken bara accepterar `tests/<fil>.py`-form i listan). Overvagande: andra spec-mallen sa 'Tillatna testandringar:' alltid listar varje testfil ordagrant nar beteendet andras. Alternativt lagg till ett andra uttryck i hooken for 'Tester som hardkodar ... godkanda av Max' som satter en bypass-flagga for en narmare definierad kategori.
- Nar innervagg_avstand_m saknas och is_normal=True skriver pil-etiketten '< 1 m' och nya textraden visar ocksa '< 1 m' per sida — visuellt redundant. Overvagande: skippa per-sida-raden for sidor utan konkret avstand, eller andra pil-etiketten till kompass-riktningen. Kraver spec-godkannande.
