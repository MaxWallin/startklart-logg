# 587 — Natt 2026-11-22: svit.sh vagrar vid KUNDFLODE=1-server

## AQE — Gren (natt/2026-11-22)

Status: OK

```
$ bash scripts/k.sh git status
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean

$ bash scripts/k.sh git fetch origin
(ingen utdata)

$ bash scripts/k.sh git checkout main && git pull --ff-only && git rev-parse --short HEAD
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
ebff6aa

$ bash scripts/k.sh git checkout -b natt/2026-11-22
Switched to a new branch 'natt/2026-11-22'

$ bash scripts/k.sh git push -u origin natt/2026-11-22
 * [new branch]      natt/2026-11-22 -> natt/2026-11-22
branch 'natt/2026-11-22' set up to track 'origin/natt/2026-11-22'.

$ bash scripts/k.sh git branch --show-current
natt/2026-11-22
```

## AQF — svit.sh: vagran vid KUNDFLODE=1-server (KUNDFLODE=1)

Status: OK

Beroenden (grep svit.sh):
```
tests/test_svit_sh_400.py:8:_SVIT = Path(__file__).resolve().parents[1] / 'scripts' / 'svit.sh'
tests/test_ko_specmall_310.py:19:    for fras in ('bara berorda testfiler', 'scripts/svit.sh', ...):
```

Diff scripts/svit.sh:
```
@@ -37,6 +37,15 @@ esac
 export MEJL_TRANSPORT=mock
 echo 'SVIT MEJL_TRANSPORT=mock' >> "$LOGG"

+# Session 587: vagran om en lokal KUNDFLODE=1-server redan lyssnar pa 8000.
+LPIDS=$(lsof -ti:8000 -sTCP:LISTEN 2>/dev/null)
+for p in $LPIDS; do
+    if ps -E -p "$p" -o command= 2>/dev/null | grep -q 'KUNDFLODE=1'; then
+        echo "SVIT STOPP: lokal server med KUNDFLODE=1 lyssnar pid=$p" | tee -a "$LOGG"
+        exit 4
+    fi
+done
+
 KF_LISTA_FIL='scripts/svit_kundflode.txt'
```

Syntax:
```
$ bash scripts/k.sh bash -n scripts/svit.sh && echo SYNTAX_OK
SYNTAX_OK
```

Forkontroll 4a (port 8000 tom, pidfil saknas):
```
$ bash scripts/k.sh bash -c "lsof -ti:8000 -sTCP:LISTEN; ls /tmp/startklart_svit.pid; echo done"
(tom lsof) (ingen pidfil) done
```

Prov 4b (KUNDFLODE=1 http.server + svit.sh 587):
```
SVIT STOPP: lokal server med KUNDFLODE=1 lyssnar pid=47183
exit=4
```
Forvantat 'SVIT STOPP: lokal server med KUNDFLODE=1' och exit=4, fick exakt det.

Efterkontroll 4c:
```
--pidfil--        (saknas)
--pytest--        4 (oforandrat; ingen pytest startad av svit)
--logg /tmp/svit_587.log--
SVIT MEJL_TRANSPORT=mock
SVIT STOPP: lokal server med KUNDFLODE=1 lyssnar pid=47183
```
Loggen innehaller bara MEJL_TRANSPORT- och STOPP-raden. Ingen server.sh, ingen vack_neon, ingen pytest startad.

Testfiler fran punkt 1:
```
$ bash scripts/k.sh python3 -m pytest tests/test_svit_sh_400.py tests/test_ko_specmall_310.py -q
.........
9 passed in 0.39s
```

git diff --stat (bara scripts/svit.sh):
```
 scripts/svit.sh | 9 +++++++++
 1 file changed, 9 insertions(+)
```

Commit + push:
```
[natt/2026-11-22 7034fee] Natt: svit.sh vagrar vid KUNDFLODE=1-server (587)
To https://github.com/MaxWallin/StartKlart.git
   ebff6aa..7034fee  natt/2026-11-22 -> natt/2026-11-22
```

## AQG — Avslut (SAMLAT)

Status: OK

```
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q
.....
5 passed in 0.12s

$ bash scripts/k.sh python3 scripts/granska.py --session 587 --bas origin/main
SKREV /Users/max/StartKlart/output/granskning/587.md
```

HEAD-rader:
```
HEAD natt/2026-11-22         : 7034fee
origin/natt/2026-11-22       : 7034fee
origin/main                  : ebff6aa
git branch --show-current    : main
ls /tmp/startklart_svit.pid  : saknas
```

SAMLAT: OK

VPS ej kontrollerad.

## Forslag

- svit.sh kor `ps -E` som ar BSD/macOS-flaggan. Pa Linux (VPS) finns `-E` inte;
  dar returnerar `ps -E -p ... -o command=` tomt stderr och grep matchar inte,
  sa vagran missar men ingenting hangs. Vill man att vagran ska fungera lika pa
  Linux kan man las `/proc/<pid>/environ`. Lamnas orort for natten.
- Backlog prio 2 (583-regression): 17 fel i fas A nar lokal KUNDFLODE=1-server
  redan lyste. Denna vagran forhindrar den regressionen.
