# AVSLUTSRAPPORT session 202

## IE — baslinje

Status: OK

```
$ git log -1 --format='%H %s'
6dd3bf53abaac4a4bdac7cc74d5d83cf437e523f feat(session201): konstruktionshandling for EN 15250 utan kand vikt

$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/202_hamta_vikter_tillverkare.md
    3039 /Users/max/StartKlart/output/spec/202_hamta_vikter_tillverkare.md

$ git switch main && git pull --ff-only
Already on 'main'
Already up to date.

$ ls output/ko/201/
KLAR  KOR  PAGAR  fortsatt.md  prompt.md

$ python3 scripts/baslinje.py --head 6dd3bf53abaac4a4bdac7cc74d5d83cf437e523f
BASLINJE OK

$ python3 -c "from startklart.db import query; print(query(\"SELECT COUNT(*) FROM produkt WHERE typ='eldstad' AND status='verifierad' AND (specs->>'vikt_kg' IS NULL OR specs->>'vikt_kg'='')\"))"
[{'n': 73}]
```

Nyckelord: BASLINJE. 73 verifierade eldstader utan vikt (72 enligt docs/ref/eldstad_vikt_saknas.md + 1 drift sedan session 200).

## IF — hamtning

Status: OK

```
$ bash scripts/k.sh python3 scripts/hamta_saknad_vikt.py --ut inbox/vikt/forslag_202.csv --verbose
Rader saknar vikt: 73
Hamtar Contura anvisningskatalog...
  228 PDF-lankar
Hamtar Jotul sitemap...
  57 slug-URL:ar
...
Summering:
  EJ_HITTAD: 60
  FORSLAG: 13

FORSLAG per varumarke/en_standard:
  Contura    EN 13229:2001             1
  Contura    EN 13240:2001             6
  Contura    EN 16510-2-1:2022         1
  Contura    EN 16510-2-2:2022         1
  Jotul      EN 13229                  1
  Jotul      EN 13240:2001             2
  Jotul      EN 13240:2003             1

FORSLAG > 400 kg (kvar som tunga): 0

FORSLAG per kalla_typ:
  anvisning_pdf: 9
  produktsida: 4

Exakt N for --apply --bekrafta: 13

Dry-run klar. Inga DB-andringar gjorda.

$ bash scripts/k.sh python3 scripts/dela_vikter_202.py
Contura 9 rader -> inbox/dop/contura_anvisning_202.jsonl
Jotul   4 rader -> inbox/dop/jotul_vikt_202.csv
```

Nyckelord: vikt_kg. 13 nya vikter (9 Contura via anvisnings-PDF, 4 Jotul via produktsida). 0 > 400 kg. 60 fortfarande utan vikt (inkl. 10 EN 15250-kakelugnar). Ingen DB-andring. Fil `inbox/vikt/forslag_202.csv` (73 rader), `inbox/dop/contura_anvisning_202.jsonl` (9 rader), `inbox/dop/jotul_vikt_202.csv` (4 rader).

## IG — granskning av resultatet

Status: OK

```
$ bash scripts/k.sh python3 scripts/stickprov_vikter_202.py
--- Contura 51 ---
URL : https://www.contura.eu/download/18.df0648a1665f384bb9aab/1790596458364/iav_contura_510_style_global.pdf
    97 kg
    97 kg
    97 kg
    97 kg
    97 kg
--- Contura 52 ---
URL : https://www.contura.eu/download/18.df0648a1665f384bb9aac/1788521223836/iav_contura_520_style_global.pdf
    206 kg
    206 kg
    206 kg
    206 kg
    206 kg
--- Contura 620S ---
URL : https://www.contura.eu/download/18.df0648a1665f384bb9ab7/1770817042402/iav_contura_620_style_global.pdf
    250 kg
    250 kg
    250 kg
    250 kg
    250 kg

$ bash scripts/k.sh python3 -c "..."  # regex-stickprov pa Jotul
jotul-f-163 -> 115 (forvantad 115 )
   kontext: ...nlNL":"Gewicht (kg)",...,"svSE":"Vikt (kg)"},"value":"115"
jotul-f-176-zensoric -> 182.7 (forvantad 183 )
   kontext: ...nlNL":"Gewicht (kg)",...,"svSE":"Vikt (kg)"},"value":"182.7"
jotul-f-520 -> 170 (forvantad 170 )
   kontext: ...nlNL":"Gewicht (kg)",...,"svSE":"Vikt (kg)"},"value":"170"
jotul-i-320 -> 180 (forvantad 180 )
   kontext: ...nlNL":"Gewicht (kg)",...,"svSE":"Vikt (kg)"},"value":"180"
```

Nyckelord: Hamtning 2026-10-19. Fem stickprov (3 Contura PDF + 2 Jotul HTML) bekraftade raden/falten dar vikten star. docs/ref/eldstad_vikt_saknas.md fick nytt avsnitt `Hamtning 2026-10-19 (session 202)` med tabell, 0 vikter > 400 kg, rimlighetskontroll — alla 13 ligger inom +/-30 % mot samma serie i DB (mestadels exakt match i DB; Contura 52 = 520 Style 206 kg, Contura 620S/620T = 620 Style 250 kg, Jotul F 163 C = F 163 115 kg, F 176 = F 176 Zensoric 182,7 kg, F 520 HT = F 520 170 kg).

## IH — avslut

Status: OK

```
$ bash scripts/k.sh bash scripts/server.sh start
SERVER OK

$ bash scripts/k.sh python3 -m pytest tests/ -q
2300 passed, 1 skipped, 54 warnings in 1198.56s (0:19:58)

$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q
5 passed in 0.08s

$ git add STATUS.md docs/ref/eldstad_vikt_saknas.md docs/status_arkiv.md scripts/dela_vikter_202.py scripts/stickprov_vikter_202.py
$ git commit -m 'data(session202): vikter hamtade fran tillverkarna, ej inlasta'
[main 6db0010] data(session202): vikter hamtade fran tillverkarna, ej inlasta
 5 files changed, 219 insertions(+), 14 deletions(-)
 create mode 100644 scripts/dela_vikter_202.py
 create mode 100644 scripts/stickprov_vikter_202.py

$ git push origin main
   6dd3bf5..6db0010  main -> main

$ bash scripts/server.sh stop && bash scripts/server.sh status
stoppad

$ python3 scripts/spegla_docs.py
Speglat 31 filer till /Users/max/StartKlart/output/docs

$ python3 scripts/granska.py --session 202 --bas 6dd3bf5 --inga-arkiv
SKREV /Users/max/StartKlart/output/granskning/202.md
```

Nyckelord: granska. Hela sviten gron (2300 passed, 1 skipped). Commit + push till main. Spegla + granska korda. Server stoppad. VPS: ej kontrollerad (inga serverkommandon).

Fallet kommando under korningen (redovisas enligt granska 202.md):
- 2026-10-19T13:38:45Z exit=1 python3 -c "SELECT ..." — SQL med `%'`-placeholder i LIKE-mounster; rattades omedelbart med en andra variant som anvande `%s`-placeholders. Pakverkade inga artefakter; data till rimlighetstabellen hamtades i den rattade koJningen.

## Forslag

1. Max kan skriva de 13 hamtade vikterna till DB med `python3 scripts/hamta_saknad_vikt.py --csv inbox/vikt/forslag_202.csv --apply --bekrafta 13`. Alla har kalla, alla ligger inom +/-30 % mot samma serie i DB, inga > 400 kg. Fasadregel och konstruktionshandling pakverkas inte eftersom vikterna ar < 400 kg.
2. Fur de 60 kvarvarande (52 Contura + 8 Jotul) kan `scripts/skorda_anvisning.py --ut inbox/dop/contura_anvisning_202b.jsonl --tillverkare contura --varumarke Contura` koras for att samla fler installationsanvisningar; manga delar PDF med andra varianter sa `flera_varden` ar att vanta (och den har sessionen hamtar bara entydiga vikter).
3. EN 15250-kakelugnarna (10 st: Allmoge 520/521/523/524, Carina 522, Duo 103, Herrgard Classic 201, Rustik 101, Safir Classic 205, Sonya 503) kraver atergangssokning hos atererfursaljare — Contura publicerar bara broschyrer/produktblad (ej installationsanvisning som PDF) for Allmoge/Carina/Sonya-serierna.

## HEAD

- HEAD lokalt : 6db0010cf7a2df8c1cf8ddb5a499d15ca3a6dad3
- origin/main : 6db0010cf7a2df8c1cf8ddb5a499d15ca3a6dad3
- VPS         : ej kontrollerad (inga serverkommandon)
