# Session 597 — Kontraktstest: 591 bakatkompatibla montorfalt

## ARP — Ratta

Status: OK

Spec storlek:
```
    2111 /Users/max/StartKlart/output/spec/597_kontraktstest_montorfalt.md
```

git status / pull:
```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
Already up to date.
```

Route montor_* (startklart/routes/eldstad.py):
```
586:    montor_orgnr: Optional[str] = Form(None),
587:    montor_namn: Optional[str] = Form(None),
588:    montor_telefon: Optional[str] = Form(None),
589:    montor_epost: Optional[str] = Form(None),
862:        montor_namn = None
863:        montor_telefon = None
864:        montor_epost = None
865:        montor_orgnr = None
1432:                montor_namn='',
1435:                montor_epost='',
```

Grep i static/js: inga trafftar for montor_orgnr/namn/telefon/epost. JS skickar inte dessa falt.

Andring i tests/test_frontend_kontrakt.py (bara detta):
```
+# 591: tas emot av routen for gamla klienter men skickas inte langre fran JS och skrivs aldrig ut (Max 2026-11-22).
+BAKATKOMPATIBLA = ['montor_orgnr', 'montor_namn', 'montor_telefon', 'montor_epost']
+
 def test_alle_eldstad_params_i_js():
     ...
     for name in params:
+        if name in BAKATKOMPATIBLA:
+            continue
         ...
+
+def test_bakatkompatibla_montorfalt_skickas_ej_fran_js():
+    """591: JS far INTE skicka montor_orgnr/namn/telefon/epost; routen tar emot dem for gamla klienter."""
+    ...
+    assert skickade == [], ...
```

Pytest (tests/test_frontend_kontrakt.py + 591-testet + montor_tilluft + kundflode_installator):
```
======================== 56 passed, 1 warning in 24.16s ========================
```

Nyckelord: BAKATKOMPATIBLA — OK (finns i test-filen).

## ARQ — Avslut

Status: OK

Commit + push:
```
[main 31c2aa2] Kontraktstest: 591 bakatkompatibla montorfalt (597)
 1 file changed, 16 insertions(+)
To https://github.com/MaxWallin/StartKlart.git
   e5321be..31c2aa2  main -> main
```

granska.py:
```
SKREV /Users/max/StartKlart/output/granskning/597.md
```

Server (startad for pytest, stoppad efteråt): `lsof -ti:8000 -sTCP:LISTEN` → exit 1 (ingen lyssnare).

Nyckelord: SAMLAT — rad finns sist.

## Forslag

- Ovriga stallen som fortfarande anvander montor_namn/telefon/epost (startklart/routes/attefall.py, startklart/routes/mejl.py, startklart/generators/kundguide.py, startklart/mejl/byggare.py, manga tester och e2e-scripts). Rutten eldstad nollar redan dessa (eldstad.py:862-865), men attefall-rutten tar fortfarande emot och skriver ut dem (attefall.py:204-210). Om 591-beslutet ska galla overallt bor attefall-rutten fa samma behandling — separat spec.
- Tests/test_frontend_eldstad_behavior.py:547-548 har hardkodade `fd.append('montor_namn', ...)` i en JS-sträng i testet. Behover rensas om det ska bevisa 591 i JS-beteendet — separat spec.

## Sist

HEAD main: 31c2aa241ef53986a47530c4a9b127b4670d85ee
origin/main: 31c2aa241ef53986a47530c4a9b127b4670d85ee
git branch --show-current: main
VPS ej kontrollerad.

SAMLAT: OK
