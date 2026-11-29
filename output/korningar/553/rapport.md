RIKTIGT MEJL: ja

# Session 553 — svit.sh fas B med MEJL_TRANSPORT=mock + orsak till 552-stoppet

Spec: `output/spec/553_svit_mejl_mock.md` (2366 bytes, OK).

## AHV — orsak och rattning

### Specstorlek
```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/553_svit_mejl_mock.md
    2366 /Users/max/StartKlart/output/spec/553_svit_mejl_mock.md
```
2366 bytes = forvantad storlek. OK.

### Ko 552 och HEAD/origin
```
$ bash scripts/k.sh ls output/ko/552/
DEPLOY_GODKAND.anvand  KLAR  KOR  PAGAR  fortsatt.md  prompt.md
$ bash scripts/k.sh git -C /Users/max/StartKlart branch --show-current
main
$ bash scripts/k.sh git -C /Users/max/StartKlart pull --ff-only
Already up to date.
$ bash scripts/k.sh git -C /Users/max/StartKlart rev-parse HEAD origin/main
d6aad671e901422fba031b33129fc309666701cf
d6aad671e901422fba031b33129fc309666701cf
```
`KLAR` finns i output/ko/552. HEAD = origin/main (40 tecken). OK.

### Hur fas B startar servern och vilken MEJL_TRANSPORT (fore rattning)
```
$ grep -n 'server.sh start' scripts/svit.sh
51:    bash scripts/server.sh start >> "$LOGG" 2>&1
155:        bash scripts/server.sh start KUNDFLODE=1 >> "$LOGG" 2>&1
```
Fas B i `scripts/svit.sh:155` startade servern med `bash scripts/server.sh start KUNDFLODE=1`.

```
$ grep -nE 'ENVARGS|MEJL_TRANSPORT' scripts/server.sh (fore rattning)
48:    ENVARGS=(PILOTSPARR=0)
49:    for a in "$@"; do case "$a" in *=*) ENVARGS+=("$a");; esac; done
```
`scripts/server.sh` satte inte `MEJL_TRANSPORT`, sa defaulten foll ut:
```
$ grep -n 'MEJL_TRANSPORT' startklart/config/__init__.py
72:MEJL_TRANSPORT = os.environ.get('MEJL_TRANSPORT', 'rest')
```
Defaulten `rest` galler nar MEJL_TRANSPORT inte ar satt. Fas B kordes alltsa med MEJL_TRANSPORT=rest.

### Bevis for reella mejlforsok i 552
`/api/mejl/kund/skicka` vaktar bara pa `KUNDFLODE`, inte `MEJL_AKTIV`:
```
$ grep -nE 'MEJL_AKTIV|KUNDFLODE|def kund_skicka' startklart/routes/mejl.py | head
16:    MEJL_AKTIV,
50:    return {'aktiv': MEJL_AKTIV, 'meddelande_mall': _MEDDELANDE_MALL, 'kundflode': False}
168:def skicka(req: SkickaRequest):
171:    if not MEJL_AKTIV:
387:@router.post('/api/mejl/kund/skicka')
388:def kund_skicka(req: KundSkickaRequest):
389:    if not KUNDFLODE:
390:        raise HTTPException(404, 'Kundflodet ar inte aktivt')
```
552:ans `logs/server.log` (fore dagens omstart som trunkerade filen) hade 4 POST till `/api/mejl/kund/skicka`:
```
154:INFO:     127.0.0.1:55083 - "POST /api/mejl/kund/skicka HTTP/1.1" 200 OK
555:INFO:     127.0.0.1:55091 - "POST /api/mejl/kund/skicka HTTP/1.1" 200 OK
956:INFO:     127.0.0.1:55098 - "POST /api/mejl/kund/skicka HTTP/1.1" 200 OK
957:INFO:     127.0.0.1:55100 - "POST /api/mejl/kund/skicka HTTP/1.1" 200 OK
```
Rakning: 4 lyckade POST. `grep -nE 'MejlFel|502|500 Internal' logs/server.log` gav 0 trafftar — ingen `MejlFel` kastades, inget 502 returnerades. `startklart/mejl/utskick.py:108-115` → `MEJL_TRANSPORT != 'mock'` + `!= 'smtp'` → anrop till `startklart/mejl/rest.py:91 skicka_mejl_rest`, som postar till Cloudflare Email Sending API (`api.cloudflare.com/client/v4/accounts/%s/email/sending/send`). 200 fran FastAPI-handlern innebar `body.success=True` fran Cloudflare — reella leveransforsok. Recipientdomain: `example.se` (ur `tests/test_mejl_kund_542.py:451` + `tests/test_amne_548.py:140,182` — `kund@example.se`). RIKTIGT MEJL: ja.

### Rattning
`scripts/server.sh` (start-grenen, rader 48-61 efter rattning):
```
    ENVARGS=(PILOTSPARR=0)
    HAR_MEJL_TRANSPORT=0
    HAR_KUNDFLODE_1=0
    for a in "$@"; do
        case "$a" in
            MEJL_TRANSPORT=*) HAR_MEJL_TRANSPORT=1 ;;
            KUNDFLODE=1) HAR_KUNDFLODE_1=1 ;;
        esac
        case "$a" in *=*) ENVARGS+=("$a");; esac
    done
    if [ "$HAR_KUNDFLODE_1" = 1 ] && [ "$HAR_MEJL_TRANSPORT" = 0 ] && [ -z "$MEJL_TRANSPORT" ]; then
        ENVARGS+=(MEJL_TRANSPORT=mock)
    fi
```
`scripts/svit.sh:155` (efter rattning):
```
        MEJL_TRANSPORT="${MEJL_TRANSPORT:-mock}" bash scripts/server.sh start KUNDFLODE=1 >> "$LOGG" 2>&1
```
Satter `MEJL_TRANSPORT=mock` om caller inte explicit satt det (vare sig som arg eller env).

### Prov: start + env + tester
```
$ bash scripts/k.sh bash /Users/max/StartKlart/scripts/server.sh start KUNDFLODE=1
NEON VAKEN 1.7
SERVER OK
$ bash scripts/k.sh ps -E -ww -p <pid> | tr ' ' '\n' | grep -E '^(MEJL_TRANSPORT|KUNDFLODE|PILOTSPARR)='
PILOTSPARR=0
KUNDFLODE=1
MEJL_TRANSPORT=mock
```
MEJL_TRANSPORT=mock aktiverad av server.sh-rattningen.

Tester (lokal server):
```
$ bash scripts/k.sh python3 -m pytest tests/test_mejl_kund_542.py tests/test_amne_548.py tests/test_mejl_kund_541.py -rs
tests/test_mejl_kund_542.py .........                                    [ 30%]
tests/test_amne_548.py ..                                                [ 36%]
tests/test_mejl_kund_541.py ...................                          [100%]
30 passed, 1 warning in 27.16s
```
Forvantat: 0 failed. Faktiskt: 0 failed. OK.

**Status: OK**
Nyckelord: MEJL_TRANSPORT=mock.

## AHW — avslut

### STATUS.md + storlek
```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/STATUS.md
   13608 /Users/max/StartKlart/STATUS.md
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -rs | tail -1
============================== 5 passed in 0.15s ===============================
```
STATUS.md 13608 bytes < 20000. Session 553 overst. Session 546 flyttad till `docs/status_arkiv.md`. `test_docs_storlek` 5 passed. OK.

### Commit + push
```
$ bash scripts/k.sh git -C /Users/max/StartKlart log --oneline -3
f464df3 docs: uppdatera CLAUDE.md och STATUS.md
d2999c4 553: svit.sh fas B och server.sh satter MEJL_TRANSPORT=mock default nar KUNDFLODE=1
d6aad67 551: vack Neon fore server.sh/svit.sh startar servern
$ bash scripts/k.sh git -C /Users/max/StartKlart push origin main
To https://github.com/MaxWallin/StartKlart.git
   d6aad67..f464df3  main -> main
```
OK.

### spegla_docs.py
```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
```
OK.

### Server stoppad
```
$ bash scripts/k.sh bash /Users/max/StartKlart/scripts/server.sh stop
(stoppad)
$ bash scripts/k.sh bash /Users/max/StartKlart/scripts/server.sh status
stoppad
```
OK.

### granska.py
```
$ bash scripts/k.sh python3 scripts/granska.py --session 553 --bas d6aad67
SKREV /Users/max/StartKlart/output/granskning/553.md
```
Granskningsrapport: `output/granskning/553.md`. OK.

**Status: OK**
Nyckelord: granska.

## Forslag

- **OUTPUT_DIR-buggen i `startklart/config/__init__.py:26` kvar** (fran 545/548/552 Forslag). `_SRC` ligger i `startklart/config/`, sa `OUTPUT_DIR = _SRC/../output` pekar pa `startklart/output/`, inte repo-rotens `output/`. Mock-mejl skrivs daremot till repo-rotens `output/mock_mejl/` (via `startklart/mejl/utskick.py:83-85`). Rattning: `OUTPUT_DIR = os.path.join(_SRC, '..', '..', 'output')`. Omfattar inte 553:ans fix (symptomet var rest vs mock, inte sokvagen), men ratta i egen session innan `test_mejl_kund_542`/`test_amne_548` ska laggas till som undantag i svit-stoppregeln.
- **Undanta `tests/test_mejl_kund_542.py` + `tests/test_amne_548.py` fran svit-stoppregeln** om dagens rattning inte raddar dem under samtlig last (tex xdist-parallellitet) — annars riskerar nasta deploy att stoppa direkt. Prov forst i nasta full-svit utan undantag.
- **Lagg handler-vakt**: `startklart/routes/mejl.py:387 kund_skicka` bor avvisa med 503 om `MEJL_TRANSPORT not in ('mock','smtp','rest')` eller ratta sagt — kraft en explicit `MEJL_AKTIV`-check innan reell trafik slapps ut, liknande `startklart/routes/mejl.py:171`. Hindrar att kundflodet oavsiktligt skickar fran test-/dev-miljoer igen.
- **552:ans AHQ-omkorning behover omkoras** mot rattningen (svit.sh fas B kor nu mock); 552-deployen ar fortfarande blockerad av stopp-regel (4) men rotorsaken ar atgardad.

## HEAD

- Lokalt: `f464df308fdfe9cfae7c7c4cccd9b58cb278f26c`
- origin/main: `f464df308fdfe9cfae7c7c4cccd9b58cb278f26c`
- VPS: ej kontrollerad (ingen deploy)

SAMLAT: OK
