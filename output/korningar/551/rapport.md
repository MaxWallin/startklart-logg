# Rapport session 551 — svit.sh/server.sh vacker Neon fore uvicorn

Spec `output/spec/551_svit_neon_uppvarmning.md` (1897 bytes). Pa main, ingen deploy.

HEAD vid start lokalt = origin/main = `9423e9679f73853412e80c2c4891d701cce8b160`.

## AHO — uppvarmning: Status: OK

Krav: `output/ko/550` har KLAR eller AVBRUTEN. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).

```
$ bash scripts/k.sh ls /Users/max/StartKlart/output/ko/550/
DEPLOY_GODKAND.anvand
KLAR
KOR
PAGAR
fortsatt.md
prompt.md
$ bash scripts/k.sh git -C /Users/max/StartKlart switch main
Already on 'main'
$ bash scripts/k.sh git -C /Users/max/StartKlart pull --ff-only
Already up to date.
$ bash scripts/k.sh git -C /Users/max/StartKlart rev-parse HEAD
9423e9679f73853412e80c2c4891d701cce8b160
$ bash scripts/k.sh git -C /Users/max/StartKlart rev-parse origin/main
9423e9679f73853412e80c2c4891d701cce8b160
```

Ny `scripts/vack_neon.py`: oppnar EN direkt psycopg-anslutning med DSN laddat som appen (`load_dotenv` + `os.environ.get('NEON_DATABASE_URL')`); `connect_timeout=60`, `SELECT 1`; upp till 3 forsok med 10 s paus; skriver `NEON VAKEN <sek>` eller `NEON SVARAR INTE` och exit 1. DSN skrivs aldrig ut.

`scripts/server.sh start` kor vack_neon.py forst och skriver `SVIT STOPP: Neon svarar inte` + exit 1 om det faller (ingen server-start).

`scripts/svit.sh` kor vack_neon.py fore fas A (nar servern inte redan svarar) och fore fas B (efter `stop` + 2 s paus, fore `start KUNDFLODE=1`). Vid fall skriver sviten `SVIT STOPP: Neon svarar inte` och avbryter innan pytest.

Prov lokalt:

```
$ bash scripts/k.sh python3 /Users/max/StartKlart/scripts/vack_neon.py
NEON VAKEN 1.1
$ bash scripts/k.sh bash /Users/max/StartKlart/scripts/server.sh start KUNDFLODE=1
NEON VAKEN 0.3
SERVER OK
$ bash scripts/k.sh curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8000/health
200
$ bash scripts/k.sh python3 -m pytest /Users/max/StartKlart/tests/test_cacheversion_519.py /Users/max/StartKlart/tests/test_matpunkt_546.py -q -rs
........                                                                 [100%]
8 passed, 5 warnings in 6.12s
$ bash scripts/k.sh bash /Users/max/StartKlart/scripts/server.sh stop
$ bash scripts/k.sh bash /Users/max/StartKlart/scripts/server.sh status
stoppad
```

Commit och push:

```
$ bash scripts/k.sh git -C /Users/max/StartKlart commit ...
[main d6aad67] 551: vack Neon fore server.sh/svit.sh startar servern
 5 files changed, 107 insertions(+), 28 deletions(-)
 create mode 100755 scripts/vack_neon.py
$ bash scripts/k.sh git -C /Users/max/StartKlart push origin main
   9423e96..d6aad67  main -> main
```

STATUS.md: Session 551 overst (2026-11-16, Neon-uppvarmning i svit.sh). Session 545 flyttad till `docs/status_arkiv.md`. STATUS.md 14389 bytes (< 20000). `tests/test_docs_storlek.py`: `5 passed in 0.12s`.

Nyckelord: NEON VAKEN.

## AHP — avslut: Status: OK

Servern stoppad fore avslutet.

```
$ bash scripts/k.sh bash /Users/max/StartKlart/scripts/server.sh status
stoppad
$ bash scripts/k.sh python3 /Users/max/StartKlart/scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
$ bash scripts/k.sh python3 /Users/max/StartKlart/scripts/granska.py --session 551 --bas 9423e9679f73853412e80c2c4891d701cce8b160
SKREV /Users/max/StartKlart/output/granskning/551.md
```

Granskning (sammandrag ur `output/granskning/551.md`):
- GIT HEAD: `d6aad671e901422fba031b33129fc309666701cf`; 1 commit sedan basen (`d6aad67 551: vack Neon ...`).
- 5 filer andrade (STATUS.md, docs/status_arkiv.md, scripts/server.sh, scripts/svit.sh, scripts/vack_neon.py).
- Nya filer: `A scripts/vack_neon.py`.
- Produktionskommandon: inga. Sakerhet: inga.
- Fallna kommandon i perioden: 3 `scripts/svit.sh 550` (session 550 STOPP, kand bas-situation).
- Pytest-rader for denna session: `8 passed, 5 warnings in 6.12s` (rokprov), `5 passed in 0.12s` (test_docs_storlek). Skippade i rokproven: 0.

Nyckelord: granska.

## Forslag

1. Overvag att lagga vack_neon.py aven i `scripts/svit.sh` innan ens den initiala `halsa`-kollen — just nu kor sviten inte vack_neon.py om servern raknas som halsosam vid start, vilket kan dolja en kallstartskansla efter lang pysa (idag hoppar vi over det eftersom servern redan ar igang).
2. `scripts/vack_neon.py` loggar inte vilken forsok som lyckades. En valfri `--verbose` kunde skriva `forsok=N sek=X` for felsokning utan att avsloja DSN.
3. `tests/test_docs_storlek.py` ger inte varning innan grans naddes. Utvidga med en soft-grans pa 90 % (18000 B) som varnar men inte faller.

## HEAD

- HEAD lokalt: `d6aad671e901422fba031b33129fc309666701cf`
- origin/main: `d6aad671e901422fba031b33129fc309666701cf`
- VPS: ej kontrollerad.

SAMLAT: OK
