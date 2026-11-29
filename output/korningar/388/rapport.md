# AVSLUTSRAPPORT — Session 388

## IR — BASLINJE

Nyckelord: BASLINJE.

```
$ ls output/ko/387/
KLAR
KOR
PAGAR
fortsatt.md
prompt.md

$ git switch main && git pull --ff-only
Already on 'main'
Already up to date.

$ git rev-parse HEAD
befbc6968ef2eec170936f8d46da91a52842c5c5
$ git rev-parse origin/main
befbc6968ef2eec170936f8d46da91a52842c5c5

$ python3 scripts/baslinje.py
BASLINJE anvander HEAD befbc6968ef2eec170936f8d46da91a52842c5c5
BASLINJE OK

$ python3 output/korningar/388/dumpa_fore.py
dumpat=192 till /Users/max/StartKlart/output/korningar/388/fore.json

$ python3 -m pytest tests/test_skriv_rokror_388.py -q
.........                                                                [100%]
9 passed in 0.15s

$ python3 scripts/skriv_rokror_388.py --dry-run
=== URVAL (tar bort flaggan endast_ytterdiameter) (76 rader) ===
  ...
SUMMA = 76
dry-run klar. inga db-andringar. (anvand --apply --bekrafta 76)

$ diff /tmp/urval_b_386.txt /tmp/urval_388.txt
(tom)
```

Status: OK.

## IS — flaggor

Nyckelord: flaggor.

```
$ python3 scripts/skriv_rokror_388.py --apply --bekrafta 76
=== URVAL (tar bort flaggan endast_ytterdiameter) (76 rader) ===
  7b68fbff-982b-4d5d-b3d9-0a09dd26e917 | 310 | FORE: flaggor=['endast_ytterdiameter'] kalla=Contura 2026-11-04 | EFTER: flaggor=[] kalla=Contura 2026-11-04
  ... (74 rader till) ...
  bb3bb562-3abe-4c47-a17b-ec48ee3e8338 | i8G | FORE: flaggor=['endast_ytterdiameter'] kalla=Contura 2026-11-04 | EFTER: flaggor=[] kalla=Contura 2026-11-04
SUMMA = 76
skrivna=76

$ python3 output/korningar/388/kontroll_efter.py
Contura med kalla=Contura 2026-11-04 som har endast_ytterdiameter kvar: 0 (forvantat 0)
Contura med endast_ytterdiameter totalt: 6
  21129ae2-a568-4afe-bc86-baa2c12cfa7b | i5 | rokror=None | kalla=None
  2ab8c635-b924-4413-8553-4b53516520ef | 210 | rokror=None | kalla=None
  2af7ab5a-084a-476d-af4f-429e1ea425cb | i5 | rokror=None | kalla=None
  7c874433-d15f-4fdc-8671-62ea741bc653 | i20 | rokror=None | kalla=None
  966de140-fd8d-4d9f-89ca-40012af471da | i10 | rokror=None | kalla=None
  e51fb73b-6eaf-4da4-a2ea-a20ad492b2d9 | 210 | rokror=None | kalla=None
Contura med andrat falt utanfor flaggor: 0 (forvantat 0)

$ python3 scripts/kontrollera_integritet.py
=== Integritetskontroll ===
Produkter i DB: 284
Dokument i DB: 287
OK : Alla produkter har minst ett dokument
... (alla kontroller OK) ...
RESULTAT: OK
```

De 6 Contura som har flaggan kvar saknar `rokror_diameter_mm` i specs och är inte del av session 386:s urval B — de lämnas orörda enligt spec ("de ska vara utan rokror-varde"). Raden `KAND: 76 Contura med endast_ytterdiameter` ur `kontrollera_integritet.py` är borta.

Status: OK.

## IT — granska

Nyckelord: granska.

```
$ python3 -m pytest tests/test_skriv_rokror_388.py tests/test_docs_storlek.py -q
..............                                                           [100%]
14 passed in 0.21s

$ wc -c STATUS.md CLAUDE.md
   17023 STATUS.md
   29994 CLAUDE.md

$ git commit -m "data(session388): ta bort flaggan endast_ytterdiameter for 76 Contura"
[main 35dbb31] data(session388): ta bort flaggan endast_ytterdiameter for 76 Contura
 4 files changed, 340 insertions(+), 9 deletions(-)

$ git push origin main
(2026-11-04T11:02:02Z Internal Server Error — retry OK)
   befbc69..35dbb31  main -> main

$ python3 scripts/spegla_docs.py
Speglat 36 filer till /Users/max/StartKlart/output/docs

$ bash scripts/server.sh status
stoppad

$ python3 scripts/granska.py --session 388 --bas befbc6968ef2eec170936f8d46da91a52842c5c5
SKREV /Users/max/StartKlart/output/granskning/388.md
```

Fallna kommandon ur `output/granskning/388.md`:
- `2026-11-04T11:02:02Z` `git push origin main` — `remote rejected ... Internal Server Error` (GitHub transient). Omkörning direkt efter lyckades: `befbc69..35dbb31  main -> main`.

Status: OK.

## Förslag

- `UPDATE_B` i `scripts/skriv_rokror_384.py` hade behövt ta bort `endast_ytterdiameter` ur flaggor i samma körning som värdet sattes — session 388 blev en följd av att den klausulen saknades. Om liknande data-skript i framtiden sätter ett värde som gör en flagga obsolet bör flagga + värde uppdateras i samma UPDATE, så en separat efterkörning inte behövs. Nytta: en commit, ett urval. Risk: vid två samtidiga villkor (A och B) behövs separata UPDATE-satser som också rör flaggor.
- `logs/server.pid` dyker ibland upp i `git status` (session 386 noterade detsamma). Att lägga in `logs/*.pid` i `.gitignore` tystar bruset. Nytta: ren status. Risk: inga.
- `git push origin main` föll en gång under sessionen med `Internal Server Error` från GitHub (transient). Om `scripts/k.sh` eller en wrapper kring `git push` försöker igen automatiskt vid 5xx (max 3 gånger med expo-backoff) skulle sessionslut inte avbrytas av tillfälliga server-fel. Nytta: färre manuella omkörningar. Risk: döljer upprepade GitHub-haverier.

## HEAD

- Lokal HEAD: `35dbb31`
- origin/main: `35dbb31`
- VPS: ej kontrollerad.
