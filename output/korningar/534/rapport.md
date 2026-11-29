# Session 534 — rapport

Spec `output/spec/534_tester_sidnamn.md` (2015 B). Max B-sidnamn 2026-11-14 12:05: alt 1.
Pa main, ingen deploy. HEAD vid start lokalt = origin/main = `75d2dc8af8a04684534489eba954e77a9da5d7be`.

## AEP — tester

Status: OK.

Spec-krav: `output/ko/533/KLAR eller AVBRUTEN`. Verifierat `KLAR`:

```
$ bash scripts/k.sh ls /Users/max/StartKlart/output/ko/533/
KLAR
KOR
PAGAR
fortsatt.md
prompt.md
```

`git switch main`, `git pull --ff-only`, HEAD = origin/main:

```
$ bash scripts/k.sh git -C /Users/max/StartKlart switch main && git pull --ff-only
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.

$ bash scripts/k.sh git -C /Users/max/StartKlart rev-parse HEAD
75d2dc8af8a04684534489eba954e77a9da5d7be
$ bash scripts/k.sh git -C /Users/max/StartKlart rev-parse origin/main
75d2dc8af8a04684534489eba954e77a9da5d7be
```

Andringar (fil, rad, fore/efter, skal — ny betydelse: vanster/hoger sett framifran, se 532-rapporten):

1. `tests/test_placering_zoner_319.py` rad 30-31 (`test_stralavstand_rak_byggnad_bak_mot_narmaste_vagg`): byt d_v <-> d_h vid rg=270.

   Fore:
   ```
       assert abs(d_v - (2.0 - 0.3 - ELDSTAD_BREDD_M / 2)) < 0.01, d_v
       assert abs(d_h - (12.0 - 0.3 - 2.0 - ELDSTAD_BREDD_M / 2)) < 0.01, d_h
   ```
   Efter:
   ```
       assert abs(d_v - (12.0 - 0.3 - 2.0 - ELDSTAD_BREDD_M / 2)) < 0.01, d_v
       assert abs(d_h - (2.0 - 0.3 - ELDSTAD_BREDD_M / 2)) < 0.01, d_h
   ```
   Skal: rg=270 (lucka norr) ger NEW vanster=oster (vagg x=12), hoger=vaster (vagg x=0). Pos=(2.0, 1.2): d_v = 12.0 - 2.0 - 0.3 - ED/2 = 9.4*; d_h = 2.0 - 0.3 - ED/2 = 0.8*.

2. `tests/test_placering_zoner_319.py` rad 65-66 (`test_omradesklippning_ingen_omrade_mot_kand_vagg`): byt `avst[1]` <-> `avst[2]`.

   Fore:
   ```
       assert avst[1] <= GRANS_KAND_M
       assert avst[2] > GRANS_KAND_M
   ```
   Efter:
   ```
       assert avst[1] > GRANS_KAND_M
       assert avst[2] <= GRANS_KAND_M
   ```
   Skal: pos=(0.7, 0.7), rg=270. NEW vanster (avst[1]) = oster = langt bort (>1 m); NEW hoger (avst[2]) = vaster = nara (<=1 m).

3. `tests/test_innervagg_matt_528.py` rad 97-98 (`test_pdf_innervagg_minst_1m_som_i_dag`): anpassa till nya textraden.

   Fore:
   ```
       assert s.count('< 1 m') == 2, s
   ```
   Efter:
   ```
       assert s.count('< 1 m') == 4, s
   ```
   Skal: pos=(5.3, 6.85) i 10.6x13.7, rg=0, sidor=['framfor', 'vanster']. Inga vaggar inom 1 m, bade pilarna och de nya per-sida-textraderna skriver `< 1 m` (`Innerv\u00e4gg < 1 m <vaderstreck> om eldstaden (<sida> sett framifr\u00e5n).`). 2 pilar + 2 textrader = 4 forekomster.

Diff-stat:

```
$ bash scripts/k.sh git -C /Users/max/StartKlart diff 75d2dc8^..HEAD~1 --stat tests/
 tests/test_innervagg_matt_528.py  | 2 +-
 tests/test_placering_zoner_319.py | 8 ++++----
 2 files changed, 5 insertions(+), 5 deletions(-)
```

Testkorning (filerna i spec):

```
$ bash scripts/k.sh python3 -m pytest tests/test_placering_zoner_319.py tests/test_innervagg_matt_528.py tests/test_sidnamn_532.py tests/test_pil_etikett_531.py tests/test_innervagg_knappar_528b.py tests/test_placering.py tests/test_placering_zoner_ui_319.py tests/test_planritning_pilar_355.py tests/test_planritning_rum_316.py tests/test_planritning_rum_ui_316.py --tb=short -q
.....................s.s........sss.........ssssssssss...............sss [ 96%]
sss                                                                      [100%]
54 passed, 21 skipped, 6 warnings in 11.16s
```

Pytest-slutraden: `54 passed, 21 skipped, 6 warnings in 11.16s`. 0 failed, inga nya skipped (21 skipped = Playwright-tester som kraver driver/host; samma mangd som fore andringen).

Commit + push main:

```
$ bash scripts/k.sh git -C /Users/max/StartKlart log --oneline -1
b4f9d82 534: anpassa tre tester till Max B-sidnamn (sett framifran)
```

```
$ bash scripts/k.sh git -C /Users/max/StartKlart push origin main
To https://github.com/MaxWallin/StartKlart.git
   75d2dc8..b4f9d82  main -> main
```

Nyckelord: 0 failed.

## AEQ — avslut

Status: OK.

STATUS.md: en rad lagd under `## Session 532`, "Session 534 (2026-11-14): de tre testerna anpassade till Max B-sidnamn ... Commit `b4f9d82`. Delsvit: 54 passed, 21 skipped, 0 failed." STATUS.md 16346 B (< 20000).

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/STATUS.md /Users/max/StartKlart/CLAUDE.md
   16346 /Users/max/StartKlart/STATUS.md
    8607 /Users/max/StartKlart/CLAUDE.md
   24953 total
```

```
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q
.....                                                                    [100%]
5 passed in 0.11s
```

spegla_docs:

```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

granska.py (bas = HEAD fran AEP, 40 tecken):

```
$ bash scripts/k.sh python3 scripts/granska.py --session 534 --bas b4f9d8236a73b6d78b31f1156c7ab6ae2d965445
SKREV /Users/max/StartKlart/output/granskning/534.md
```

STATUS-commit + push:

```
$ bash scripts/k.sh git -C /Users/max/StartKlart log --oneline -2
23577ea docs: uppdatera CLAUDE.md och STATUS.md
b4f9d82 534: anpassa tre tester till Max B-sidnamn (sett framifran)

$ bash scripts/k.sh git -C /Users/max/StartKlart push origin main
To https://github.com/MaxWallin/StartKlart.git
   b4f9d82..23577ea  main -> main
```

Nyckelord: granska.

## Forslag

- Hook-regeln `_tar_bort_assert` i `scripts/hooks/sparra_kommando.py` sparrade i session 532 assert-andringar i precis de tre tester som spec beskrev som "hardkodar gamla betydelsen", eftersom promten inte namngav dem i `Tillatna testandringar:`. Session 534 behovdes bara for att en strangare regelefterlevnad avkrockade produktionskod fran testerna. Overvagande: andra spec-mallen sa `Tillatna testandringar:` alltid listar varje berord testfil ordagrant (robust mot hookens `[,\s]+`-split som bara accepterar `tests/<fil>.py`-form).
- 532-rapporten namnde att per-sida-textraden och pilen bade skriver `< 1 m` nar avstand saknas (dubbel information). Session 534 anpassar bara testet, inte produktionskoden. Overvagande: andra beteendet sa textraden bara skrivs for sidor med konkret avstand, eller valj kompassriktning i pil-etiketten vid saknat avstand. Kraver spec-godkannande.

---

HEAD lokalt: `23577eaff2baf749123a004cc015ab6dc6f2de22`
origin/main: `23577eaff2baf749123a004cc015ab6dc6f2de22`
(VPS ej kontrollerad)
