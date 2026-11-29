# AVSLUTSRAPPORT session 296 — 11 Jotul 150 mm enligt tillverkarens mejlsvar

## WQ — baslinje och kontroll fore

Status: OK.

`git switch main` + `git pull --ff-only`:
```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
```

HEAD = origin/main:
```
9788552ab19ca8adabef97313dd8ed5989e1c5c2
9788552ab19ca8adabef97313dd8ed5989e1c5c2
```

`inbox/dop/jotul_svar_2026-10-27.md` finns:
```
-rw-------@ 1 max  staff  381 Oct 27 13:12 /Users/max/StartKlart/inbox/dop/jotul_svar_2026-10-27.md
```

SELECT for de 11 produkt_id, varumarke, modell, specs.rokror_diameter_mm, kalla_falt.rokror_diameter_mm, stos_ytterdiameter_mm; samt totaler per varumarke:
```
rader_funna=11
  b1c1c214-5a70-4783-921c-56a0c255bfc5 | Jotul | F 100 ECO 2 LL | rr=None | kf=dop | stos=None
  74aa8ddf-a511-40f6-82db-b3eeb6c0ca2f | Jotul | F 100 ECO 2 LL SE | rr=None | kf=dop | stos=None
  ab255dd2-c278-46da-9526-b7d6a7c95724 | Jotul | F 100 ECO.2 LL | rr=None | kf=dop | stos=None
  78ca984a-aa1a-4d72-b90b-ad599b38984c | Jotul | F 100 ECO.2 LL SE | rr=None | kf=dop | stos=None
  16095a64-f7a3-4028-ba25-56512db4142f | Jotul | F 164 | rr=None | kf=dop | stos=None
  db2e01bc-3253-47f5-becc-f19278646020 | Jotul | F 166 | rr=None | kf=dop | stos=None
  2955b3c9-48f3-4c0f-8415-c2a65771d06b | Jotul | F 200 V2 | rr=None | kf=dop | stos=None
  c6ab6691-b0ec-441f-9300-8994bdcb6f2f | Jotul | F 200 V2 | rr=None | kf=dop | stos=None
  48918c45-af7c-4cec-9839-e832d6ea789f | Jotul | F 205 V2 | rr=None | kf=dop | stos=None
  a5e7f3c9-7533-4c41-8889-d5cd330419b7 | Jotul | F 205 V2 | rr=None | kf=dop | stos=None
  660e1cab-b183-44e4-8382-aba9588e56af | Jotul | I 320 FRL | rr=None | kf=dop | stos=None
totalt_med_rokror=123
  Contura=48
  Jotul=61
  Premodul=3
  Schiedel=11
```

Jotul=61 (forvantat enligt specen). Alla 11 ar Jotul och saknar `rokror_diameter_mm`. Stos oforandrad (None).

Grep i koden for kalla-text (static/js/eldstad.js:2203):
```
var suffix = (kalla === 'anvisning') ? '(enligt installationsanvisningen)' : '(tillverkarens uppgift)';
```

Befintliga varden i koden som styr kalla_falt.rokror_diameter_mm:
- `anvisning` → `(enligt installationsanvisningen)`
- `dop`, `katalog`, `modellnamn`, `manuell` → `(tillverkarens uppgift)`

Valt `manuell` (admin-UI:ts etablerade varde for manuellt angivet varde fran tillverkare, se `tests/test_anvisning_godkann.py:115` och `startklart/routes/admin.py:1161`). Spara `output/korningar/296/fore.json`.

Nyckelord: BASLINJE.

## WR — skript med torrkorning

Status: OK.

`pytest tests/test_skriv_rokror_296.py -v`:
```
tests/test_skriv_rokror_296.py::test_exakt_11_id PASSED                  [ 25%]
tests/test_skriv_rokror_296.py::test_varde_150_och_kalla_manuell_skrivs PASSED [ 50%]
tests/test_skriv_rokror_296.py::test_fel_bekrafta_avbryter PASSED        [ 75%]
tests/test_skriv_rokror_296.py::test_satt_varde_avbryter_med_rollback PASSED [100%]

============================== 4 passed in 0.13s ===============================
```

Torrkorning `python3 scripts/skriv_rokror_296.py` (utan `--apply`):
```
rader_att_skriva=11
  b1c1c214-5a70-4783-921c-56a0c255bfc5 = 150 (kalla=manuell)
  74aa8ddf-a511-40f6-82db-b3eeb6c0ca2f = 150 (kalla=manuell)
  ab255dd2-c278-46da-9526-b7d6a7c95724 = 150 (kalla=manuell)
  78ca984a-aa1a-4d72-b90b-ad599b38984c = 150 (kalla=manuell)
  2955b3c9-48f3-4c0f-8415-c2a65771d06b = 150 (kalla=manuell)
  c6ab6691-b0ec-441f-9300-8994bdcb6f2f = 150 (kalla=manuell)
  48918c45-af7c-4cec-9839-e832d6ea789f = 150 (kalla=manuell)
  a5e7f3c9-7533-4c41-8889-d5cd330419b7 = 150 (kalla=manuell)
  16095a64-f7a3-4028-ba25-56512db4142f = 150 (kalla=manuell)
  db2e01bc-3253-47f5-becc-f19278646020 = 150 (kalla=manuell)
  660e1cab-b183-44e4-8382-aba9588e56af = 150 (kalla=manuell)
torrkorning klar. inga db-andringar.
```

Exakt 11 rader. Nyckelord: torrkorning.

## WS — skrivning och kontroll

Status: OK.

`python3 scripts/skriv_rokror_296.py --apply --bekrafta 11` (ordagrant, en gang):
```
rader_att_skriva=11
  b1c1c214-5a70-4783-921c-56a0c255bfc5 = 150 (kalla=manuell)
  74aa8ddf-a511-40f6-82db-b3eeb6c0ca2f = 150 (kalla=manuell)
  ab255dd2-c278-46da-9526-b7d6a7c95724 = 150 (kalla=manuell)
  78ca984a-aa1a-4d72-b90b-ad599b38984c = 150 (kalla=manuell)
  2955b3c9-48f3-4c0f-8415-c2a65771d06b = 150 (kalla=manuell)
  c6ab6691-b0ec-441f-9300-8994bdcb6f2f = 150 (kalla=manuell)
  48918c45-af7c-4cec-9839-e832d6ea789f = 150 (kalla=manuell)
  a5e7f3c9-7533-4c41-8889-d5cd330419b7 = 150 (kalla=manuell)
  16095a64-f7a3-4028-ba25-56512db4142f = 150 (kalla=manuell)
  db2e01bc-3253-47f5-becc-f19278646020 = 150 (kalla=manuell)
  660e1cab-b183-44e4-8382-aba9588e56af = 150 (kalla=manuell)
skrivna=11
```

SELECT efter (via `scripts/efter_296.py`):
```
rader_11_rokror_150=11
rader_11_kalla_manuell=11
totalt_med_rokror=134 (fore=123)
  Contura=48
  Jotul=72
  Premodul=3
  Schiedel=11
jotul_utan_rokror=0
stos_ytterdiameter_mm_andrad=0
```

Alla 11 har `rokror_diameter_mm=150` och `kalla_falt.rokror_diameter_mm=manuell`. Totalt = 123 + 11 = 134. Jotul 72 med varde (0 utan). `stos_ytterdiameter_mm` orord. Forvantat: alla ok. Faktiskt: alla ok.

Nyckelord: rokror_diameter_mm.

## WT — avslut

Status: OK.

Hela sviten (nohup + disown + sleep + tail):
```
2755 passed, 5 skipped, 57 warnings in 2282.90s (0:38:02)
```

0 fel.

`docs/ref/rokror_dop_tackning.md`: ny rad lagd:
```
Inlast i registret 2026-10-27 (session 296): 11 Jotul 150 mm enligt tillverkarens mejlsvar (inbox/dop/jotul_svar_2026-10-27.md); F 100 ECO.2 valfritt 125/150, 150 forifyllt.
```

`STATUS.md`: session 296 overst, `Senast uppdaterad: 2026-10-27 (session 296)`, session 292 flyttad till `docs/status_arkiv.md`. `test_docs_storlek`:
```
5 passed in 0.10s
```

Commit + push:
```
[main 2f51d5b] feat(session296): 11 Jotul 150 mm enligt tillverkarens mejlsvar
 7 files changed, 307 insertions(+), 13 deletions(-)
   9788552..2f51d5b  main -> main
```

Server stop + port 8000 fri:
```
port 8000 fri
```

`scripts/gallra_lokalt.py --radera`: Raderade: 10.

`scripts/spegla_docs.py`: `Speglat 36 filer till /Users/max/StartKlart/output/docs`.

`scripts/granska.py --session 296 --bas 9788552...`:
```
SKREV /Users/max/StartKlart/output/granskning/296.md
```

Granska visar: 1 commit, 4 nya filer (scripts/efter_296.py, scripts/fore_296.py, scripts/skriv_rokror_296.py, tests/test_skriv_rokror_296.py); fallna kommandon: `2026-10-27T13:29:58Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN` (vantat — port fri efter server stop); produktionskommando: `python3 scripts/skriv_rokror_296.py --apply --bekrafta 11` (prompten tillater detta ord fra ord); pytest: 2755/5 + 5/0. VPS: ej kontrollerad.

Nyckelord: granska.

## Forslag

1. `F 100 ECO.2` behover en kort textfix i steg 2 ("125 mm gar ocksa") — ska goras i egen kodsession enligt specen.
2. `scripts/skriv_rokror_296.py` ar nastan identisk med 234/225/214/210 — overvag en gemensam `scripts/skriv_rokror.py --csv/--ids --kalla --bekrafta`-mall for kommande inlasningar.
3. 'manuell' som kalla_falt-varde for rokror_diameter_mm fanns inte i produktion fore 296 (DB hade bara `anvisning` 109 + `katalog` 14); i session 296 kom 11 rader med `manuell`. Om du foredrar att halla DB-vardena fa, overvag att i stallet anvanda `katalog` for mejlsvar.

HEAD lokalt: `2f51d5bbdff63f576b970e46f48a32fed6a87705`
origin/main: `2f51d5bbdff63f576b970e46f48a32fed6a87705`
VPS: ej kontrollerad.
