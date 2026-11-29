# AVSLUTSRAPPORT session 490 — Deploy av DoP-data till Neon + PDF:er till R2

## XK — baslinje, rattning, torrkorning
Status: OK.

`output/ko/489b/KLAR` finns (`-rw-r--r--  1 max  staff  149 Nov 11 09:06`).
`git switch main` -> `Already on 'main'`; `git pull --ff-only` -> `Already up to date.`

```
$ ls -l output/ko/489b/KLAR
-rw-r--r--  1 max  staff  149 Nov 11 09:06 output/ko/489b/KLAR
$ git branch --show-current
main
$ git log -1 --format=%H
cd342c3f25d87941ab7a25b391d32161ef608fe2
$ git log origin/main -1 --format=%H
cd342c3f25d87941ab7a25b391d32161ef608fe2
```

SELECT (skorsten/Premodul/Schiedel/NVI) som i 489b XH: 19 rader. Diff mot `output/korningar/489b/fore.json` = 0.

```
$ diff /tmp/baslinje_490.json output/korningar/489b/fore.json; echo "exit=$?"
exit=0
```

Script-andringar i `scripts/skriv_dop_489.py`:
- Ny flagga `--utkast-modell <modell>` (action='append', kan upprepas). Overrider `ny_rad['status']` till `'utkast'` for de 'ny'-rader vars `modell` star i listan.
- Ny hjalpare `_split_produktbeteckning(s)`: splittar bade pa `|` och pa `;` nar `;` foljs av `<prefix>:\s*T\d` (ny variant inom samma post). Varje sub utan explicit variantprefix arver det senaste prefixet.
- `_bygg_specs_kompl` anropar nu `_split_produktbeteckning`.

Nya testfall i `tests/test_skriv_dop_489.py` (4 st for splittning + 2 st for `--utkast-modell`, befintliga 7 kvar):

```
$ python3 -m pytest tests/test_skriv_dop_489.py tests/test_docs_storlek.py -v
18 passed in 0.25s
```

Dry-run med `--utkast-modell 'PERMETER 25 DN (80-700) Bet.5'` till `output/dop/dryrun_490.md/.csv`:

```
$ python3 scripts/skriv_dop_489.py --dry-run --out-md output/dop/dryrun_490.md --out-csv output/dop/dryrun_490.csv --utkast-modell 'PERMETER 25 DN (80-700) Bet.5'
SUMMA rader = 23
  oforandrad = 3
  uppdatera:en_standard = 5
  ny = 9
  utkast = 6
dry-run klar. anvand --apply --bekrafta 23
```

Rad 13 (Bet.5): `status='utkast'`. Rad 9-12 + 14-15 (Bet.1-4, 6-7): `status='verifierad'`. Rad 22-23 (NVI): `status='verifierad'`. 8 ovriga nya `verifierad`, 1 ny `utkast`.

Premodul 150 (rad 2) produktbeteckning (3 poster, en beteckning per post):
```
["Premodul 150: T450-N1-D-Vm-L50080-G50/100",
 "Premodul 150: T600-N1-D-Vm-L50080-G100",
 "Premodul 150 TL: T450-N1-D-Vm-L50080-G50/100"]
```

Premodul 200 (rad 3) produktbeteckning (3 poster):
```
["Premodul 200: T450-N1-D-Vm-L50080-G50/100",
 "Premodul 200: T600-N1-D-Vm-L50080-G100",
 "Premodul 200 AIR: T450-N1-D-Vm-L50080-G50/100"]
```

Premodul 130 (rad 1): `["T450-N1-D-Vm-L50080-G50/75/100", "T600-N1-D-Vm-L50080-G75/100"]` (saknar variantprefix i kallan — oforandrad struktur).

BASLINJE skrivet.

## XL — skrivning och kontroll
Status: STOPP.

Kommandot under XL i prompten (ordagrant, en gang):
```
$ bash scripts/k.sh python3 scripts/skriv_dop_489.py --apply --bekrafta 23 --utkast-modell 'PERMETER 25 DN (80-700) Bet.5'
```

Forlopp:
1. R2 laddade upp 3 nya PDF:er fore Neon-transaktionen:
   - `dop/29c053683f3f41a43baf6968eae0a186750e2ca8ff05c19a999ad9b5e0cfa3f0.pdf` (schiedel_Prestandadeklaration_PERMETER25-316LPDF_332_23_KB.pdf)
   - `dop/106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6.pdf` (nvi_dop_file_119.pdf)
   - `dop/aebf97b99546661e89f8d51e2224396d63acc9ee9711638b78edde3d92aae0d6.pdf` (nvi_dop_file_117.pdf)
2. Neon-transaktionen startade. Bet.1-Bet.4 INSERTs (status='verifierad') gick igenom.
3. Bet.5 INSERT (status='utkast') kraschade:

```
psycopg.errors.CheckViolation: new row for relation "produkt" violates check constraint "produkt_status_check"
DETAIL:  Failing row contains (..., PERMETER 25 DN (80-700) Bet.5, ..., utkast, ...)
```

Check-constraint for produkt.status (Neon):
```
$ python3 /tmp/check_constraint.py
{'conname': 'produkt_status_check', 'pg_get_constraintdef':
 "CHECK ((status = ANY (ARRAY['skelett'::text, 'kandidat'::text, 'verifierad'::text])))"}
```

**'utkast' tillats INTE av produkt_status_check.** Buggen ar inte en effekt av session 490 — den finns ocksa i 489b-planen for de 6 utkast-UPDATE:na pa SMOOTH AIR 120-200 (`SQL_UPDATE_STATUS` pa rad 376 satter status='utkast'). Buggen uppenbarade sig forst under --apply pa Bet.5 (INSERT:en koers fore UPDATE:na i andringslistan).

Neon rullades tillbaka av transaktionen. SELECT efter `--apply`-krasch:
```
$ python3 ... SELECT ... FROM produkt WHERE typ LIKE 'skor%' OR varumarke IN (...);
antal = 19
$ diff /tmp/efter_490.json output/korningar/489b/fore.json; echo "exit=$?"
exit=0
```

Neon ar oforandrad mot `output/korningar/489b/fore.json` (diff 0, 19 rader). Dokument-tabellen: INGEN ny rad skrevs. 6 SMOOTH AIR rader har fortfarande status='verifierad'.

R2: 3 nya PDF:er ligger kvar (orphans — ingen produkt_id pekar pa dem i dokument). Vid retry efter fix slapper `storage.exists`-kollen upload-steget direkt och endast Neon-skrivningen gors.
```
$ python3 -c "from startklart import storage; ..."
dop/29c053...pdf -> True
dop/106d6639...pdf -> True
dop/aebf97b9...pdf -> True
```

Per CLAUDE.md ('Hittas en bugg under deploy/roktest: rapportera och forslag — kor inte') avbrot jag utan att forandra DB-schemat eller kora skriptet igen. `scripts/kontrollera_integritet.py` EJ KORD. `output/korningar/489b/aterstall.py --dry-run` EJ KORD (Neon oforandrad -> aterstall skulle visa 0 andringar, AVVIKELSE mot specens "23 andringar").

## XM — avslut
Status: EJ KORD (XL stoppade).

`docs/ref/rokror_dop_tackning.md`: ingen rad lagd (inlast = 0).
`STATUS.md`: ingen ny session-rubrik.
`git commit` + `git push`: EJ KORT.
`scripts/spegla_docs.py`: EJ KORT.
`scripts/granska.py --session 490 --bas <HEAD>`: EJ KORT.
Nyckelord `granska`: EJ SKRIVET (XM ej avslutad).

## Forslag
1. Utoka `produkt_status_check` i Neon till att inkludera `'utkast'`:
   ```
   ALTER TABLE produkt DROP CONSTRAINT produkt_status_check;
   ALTER TABLE produkt ADD CONSTRAINT produkt_status_check
     CHECK (status IN ('skelett', 'kandidat', 'verifierad', 'utkast'));
   ```
   Kontrollera forst om kod/UI redan hanterar status='utkast' i select- och render-vagar. Avstamning mot `startklart/regelregister.py:17` (`_STATUS_OK = ('facit', 'utkast')` ar for regler, inte for produkt).
2. Alternativt (om 'utkast' inte onskas i produkt-tabellen): byt plan — SMOOTH AIR 120-200 ska inte flaggas som utkast via status utan t.ex. via `specs.flaggor += ['utkast']` eller egen kolumn `kvalitetsflagga`. Da behover scripts/skriv_dop_489.py bytta UPDATE:ar och INSERT-logik. Bet.5-raden `--utkast-modell`-logiken behover ocksa anpassning.
3. Oavsett val: `--apply` kan sedan koras om direkt — R2 ar redan klart (`storage.exists` -> True for de 3 nycklarna), Neon skrivs med samma andringslista.
4. `_split_produktbeteckning` splittrar aven SMOOTH 130-200 och nu blir produktbeteckning-listan 5 st (Bet 1-4 + 'Bet 5: ... ; Bet 1,2,3 med 25 mm isolering; Bet 4,5 med 50 mm isolering' som en post). Detta ar en semantiskt korrekt forbattring (en beteckning per post), men avviker fran 489b-dryrunen. Granska gaerna att det ar onskat (CLAUDE och Max har bara pekat ut Premodul 150/200; har gors samma generella fix for alla).

## HEAD
HEAD lokalt = `cd342c3f25d87941ab7a25b391d32161ef608fe2`
origin/main = `cd342c3f25d87941ab7a25b391d32161ef608fe2`
VPS = ej kontrollerad.
