# AVSLUTSRAPPORT session 234

## NA — baslinje och kontroll fore (BASLINJE)

Status: OK

```
$ git switch main && git pull --ff-only && git rev-parse HEAD && git rev-parse origin/main
Already on 'main'
Already up to date.
cad97305ca28769ac84217638046418bd16f12ed
cad97305ca28769ac84217638046418bd16f12ed

$ ls output/ko/232/
KLAR
KOR
PAGAR
fortsatt.md
prompt.md

$ python3 (CSV-filter)
FORSLAG=37
EFTER_FILTER=29
alla_jotul=True
v150=21 v125=8
alla_125_f105=True
alla_har_varde_mm_i_kalla_rad=True

$ python3 scripts/kontroll_rokror_234_fore.py
ids_i_filter=29
totalt_rokror_fore=94
alla_29_tomma=OK
```

BASLINJE: 37 FORSLAG, filter ger 29 (21 x 150, 8 x 125, alla F 105), alla har varde + mm i kalla_rad. Alla 29 produkt_id har tomt specs.rokror_diameter_mm. totalt_rokror fore=94. fore.json sparad i output/korningar/234/fore.json.

## NB — skript med torrkorning (torrkorning)

Status: OK

```
$ python3 -m pytest tests/test_skriv_rokror_234.py -q
.....                                                                    [100%]
5 passed in 0.12s

$ python3 scripts/skriv_rokror_234.py
rader_att_skriva=29
  Jøtul F 105 B = 125 (kalla=anvisning)
  (... 28 rader till ...)
  Jøtul F 620 P = 150 (kalla=anvisning)
torrkorning klar. inga db-andringar.
```

Nytt skript scripts/skriv_rokror_234.py (jsonb-merge, undantag F 100/F 200 V2/F 205 V2, --apply kraver --bekrafta N). Nytt test tests/test_skriv_rokror_234.py (5 tester, patchad DB utan Neon). Torrkorning: exakt 29.

## NC — skrivning och kontroll (rokror_diameter_mm)

Status: OK

```
$ python3 scripts/skriv_rokror_234.py --apply --bekrafta 29
rader_att_skriva=29
  ...
skrivna=29

$ python3 scripts/kontroll_rokror_234_efter.py
v150=21 v125=8
totalt_efter=123
totalt_fore=94  diff=29  vantat_diff=29
per_varumarke:
  Contura: 48
  Jøtul: 61
  Premodul: 3
  Schiedel: 11
jotul_utan_rokror_diameter_mm=11
  b1c1c214-5a70-4783-921c-56a0c255bfc5 F 100 ECO 2 LL
  74aa8ddf-a511-40f6-82db-b3eeb6c0ca2f F 100 ECO 2 LL SE
  ab255dd2-c278-46da-9526-b7d6a7c95724 F 100 ECO.2 LL
  78ca984a-aa1a-4d72-b90b-ad599b38984c F 100 ECO.2 LL SE
  16095a64-f7a3-4028-ba25-56512db4142f F 164
  db2e01bc-3253-47f5-becc-f19278646020 F 166
  2955b3c9-48f3-4c0f-8415-c2a65771d06b F 200 V2
  c6ab6691-b0ec-441f-9300-8994bdcb6f2f F 200 V2
  48918c45-af7c-4cec-9839-e832d6ea789f F 205 V2
  a5e7f3c9-7533-4c41-8889-d5cd330419b7 F 205 V2
  660e1cab-b183-44e4-8382-aba9588e56af I 320 FRL
```

De 29 raderna har ratt varde (21 x 150, 8 x 125) och kalla='anvisning'. Totalt diff=29 (94 -> 123). stos_ytterdiameter_mm orord. Contura 48, Jotul 61. 11 Jotul kvar utan varde (4 F 100 + 2 OSAKER + 4 F 200/205 V2 + 1 I 320 FRL).

## ND — avslut (granska)

Status: OK

```
$ bash scripts/server.sh start
SERVER OK

$ python3 -m pytest tests/ -q
2457 passed, 1 skipped, 54 warnings in 1796.94s (0:29:56)

$ python3 -m pytest tests/test_docs_storlek.py -q
5 passed in 0.09s

$ git add scripts/... tests/... && git commit (feat)
[main a7f4112] feat(session234): inlasning ...
$ git add STATUS.md docs/... && git commit (docs)
[main 1256743] docs: uppdatera CLAUDE.md och STATUS.md
$ git push origin main
cad9730..1256743  main -> main

$ python3 scripts/spegla_docs.py
Speglat 34 filer till /Users/max/StartKlart/output/docs

$ bash scripts/server.sh status
stoppad

$ python3 scripts/granska.py --session 234 --bas cad9730 --inga-arkiv
SKREV /Users/max/StartKlart/output/granskning/234.md
```

### Fallna kommandon
- 2026-10-21T09:00:54Z  exit=1  `ls scripts/sok_neon.py scripts/db_query.py` — vantat (sondering, filerna finns inte, inget behov).
- 2026-10-21T09:42:06Z  exit=1  `lsof -iTCP:8000 -sTCP:LISTEN -P` — vantat (port fri = ingen process = exit 1).

Pytest-slutrad: `2457 passed, 1 skipped, 54 warnings in 1796.94s (0:29:56)`.

## Forslag
- Hamta Jotul F 164 och F 166 ur en PDF som uttryckligen listar dem (idag OSAKER). Nytta: 2 fler produkter far rokrorsdiameter. Risk: ingen manual har hittats pa documents.jotulgroup.com.
- Utred F 100 ECO.2 (150/125) och F 200 V2/F 205 V2 (144) — bada ar nu undantagna. Faststall vilket invandigt matt som ska skrivas (med Max). Nytta: 8 fler produkter. Risk: 144 ar ovanligt och kan krocka med segmentknappen i steg 2.
- I 320 FRL (frittstaende, pelletskamin): hamta manual ur tillaten kalla. Nytta: en fler. Risk: ingen tillaten kalla har hittats hittills.

HEAD lokalt: 1256743fc479b56cd5b64744ab29735db1f43115
HEAD origin/main: 1256743fc479b56cd5b64744ab29735db1f43115
VPS: ej kontrollerad.
