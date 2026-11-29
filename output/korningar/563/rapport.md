# Session 563 — rapport

Specifikation: output/spec/563_svit_mejltransport_forekomst.md (2043 bytes).
Regelandring godkand: _kanda_forekomster. Loggkrav: ja. Nyckelordskrav: ja. Granskningskrav: ja.
Granskningsfil: output/korningar/563/granskning_regelexpert.md (regelexpert).

## AJM — svit.sh
Status: OK.
scripts/svit.sh: exportera MEJL_TRANSPORT=mock for hela sviten (fas A pytest + fas B-server) om inte redan satt till rest/smtp. Satt till rest/smtp -> SVIT STOPP.

Diff:
```
@@ scripts/svit.sh @@
 NNN="${1:-manuell}"
 LOGG="/tmp/svit_${NNN}.log"
 FILER_IN="${SVIT_FILER:-tests/}"
 cd "$(dirname "$0")/.." || exit 1

+# Session 563: sviten far aldrig kora med riktig mejltransport.
+# Fas A (pytest) och fas B (server) ska se MEJL_TRANSPORT=mock.
+case "$MEJL_TRANSPORT" in
+    rest|smtp)
+        echo "SVIT STOPP: MEJL_TRANSPORT=$MEJL_TRANSPORT (sviten far aldrig kora med riktig transport)" | tee -a "$LOGG"
+        exit 3 ;;
+esac
+export MEJL_TRANSPORT=mock
+echo 'SVIT MEJL_TRANSPORT=mock' >> "$LOGG"
+
 KF_LISTA_FIL='scripts/svit_kundflode.txt'
```

Syntaxkontroll:
```
$ bash scripts/k.sh bash -n /Users/max/StartKlart/scripts/svit.sh && echo 'svit.sh syntax OK'
svit.sh syntax OK
```

Nyckelord i logg (loggraden skrivs av svit.sh): 'SVIT MEJL_TRANSPORT=mock'.

## AJN — kand forekomst
Status: OK.
Lade in fasadritning.py:1704-forekomsten i data/regler/_sparrar/kanda_forekomster.json pa samma format som befintliga poster. `antal` hojt fran 81 till 82. Ingen annan andring i data/regler.

Ny post:
```
{
  "fil": "startklart/generators/fasadritning.py",
  "monster": "NVI",
  "rad": 1704,
  "citat_norm": "'nvi-hojd kan inte beraknas for utanpaliggande '"
}
```

JSON-validering:
```
$ bash scripts/k.sh python3 -c "import json; d=json.load(open('/Users/max/StartKlart/data/regler/_sparrar/kanda_forekomster.json')); print('entries:', len(d['traffar']), 'antal:', d['antal'])"
entries: 82 antal: 82
```

Regelexpert-granskning (output/korningar/563/granskning_regelexpert.md): baslinjeposten OK. "NVI-hojd" ar beteckningen i data/regler/skorstenshojd_nvi3000.json (status facit) som aven tacker utanfor_fasad-avsnittet. Inga motstridiga kallor.

Nyckelord: 'kanda_forekomster.json'.

## AJO — kontroll
Status: OK.

Fas A — lokal server med MEJL_TRANSPORT=mock (ps -E pa server-pid):
```
$ bash scripts/k.sh bash -c 'PID=$(cat logs/server.pid 2>/dev/null); ps -E -p "$PID" -o command= | tr " " "\n" | grep -E "^(MEJL_TRANSPORT|KUNDFLODE|PILOTSPARR)="'
PILOTSPARR=0
MEJL_TRANSPORT=mock
```

Fas A — pytest (env MEJL_TRANSPORT=mock):
```
$ bash scripts/k.sh env MEJL_TRANSPORT=mock python3 -m pytest tests/test_mejl_g4.py tests/test_mejl_d4.py tests/test_regelgaranti_434.py tests/test_sparr_saknad_m2m3.py tests/test_mejl_h5.py tests/test_nedladdningslank_194.py tests/test_mejl_text_plain.py tests/test_mejl_vakt_555.py -q -rs
...
59 passed, 1 warning in 5.20s
```
Forvantat: 0 failed. Fick: 0 failed.

Fas B — vack_neon, server startad med KUNDFLODE=1 MEJL_TRANSPORT=mock:
```
$ bash scripts/k.sh python3 scripts/vack_neon.py
NEON VAKEN 0.3
$ bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1 MEJL_TRANSPORT=mock
NEON VAKEN 0.3
SERVER OK
$ bash scripts/k.sh bash -c 'PID=$(cat logs/server.pid 2>/dev/null); ps -E -p "$PID" -o command= | tr " " "\n" | grep -E "^(MEJL_TRANSPORT|KUNDFLODE|PILOTSPARR)="'
PILOTSPARR=0
KUNDFLODE=1
MEJL_TRANSPORT=mock
```

Fas B — pytest (env MEJL_TRANSPORT=mock):
Forsta forsoket utan env MEJL_TRANSPORT=mock pa pytest-processen (TestClient kor i-process med sin egen env) misslyckades: `14 failed, 17 passed`. Med env MEJL_TRANSPORT=mock pa pytest-processen:
```
$ bash scripts/k.sh env MEJL_TRANSPORT=mock python3 -m pytest tests/test_mejl_kund_541.py tests/test_mejl_kund_542.py tests/test_skorsten_nock_475.py -q -rs
...
31 passed, 1 warning in 61.05s (0:01:01)
```
Forvantat: 0 failed. Fick: 0 failed. (475 gick gron pa forsta forsoket med korrekt env.)

Server stoppad efter kontrollen:
```
$ bash scripts/k.sh bash scripts/server.sh stop
(exit 0, ingen utdata)
```

HELA SVITEN KORS INTE (per spec).

Nyckelord: 'SAMLAT'.

## Forslag
- Spec AJO sager "475 far ga gron pa andra forsoket, redovisa". I denna korning gick 475 gron pa forsta forsoket med env MEJL_TRANSPORT=mock pa pytest-processen. Inget andra forsok behovdes.
- Overvag att i deploy 561c forst kora ren svit via scripts/svit.sh for att verifiera att AJM-andringen tar effekt (svit.sh satter nu MEJL_TRANSPORT=mock och misslyckas snabbt om miljon har rest/smtp).

## HEAD
- HEAD lokalt (main): 2ff04bd5c58c5b08a57fb959b5222cdca443cbff
- origin/main: 2ff04bd5c58c5b08a57fb959b5222cdca443cbff (VPS ej kontrollerad)

SAMLAT: OK
