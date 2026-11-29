# 633d - Test 591 foljer cacheversionen

## AYS - ratta testet
Status: OK

Nyckelord: cacheversion.

Diff pa tests/test_entreprenor_bara_namn_591.py (test_a2_cacheversion_hojs):

```
@@ -51,8 +51,13 @@ def test_b_rensar_gamla_sparade_varden():


 def test_a2_cacheversion_hojs():
-    '''AQT 4: ?v= hojs till 20261123c (618).'''
-    assert '?v=20261123c' in HTML
+    '''633d: alla ?v=<cacheversion> i HTML ar samma och >= 20261123c.'''
+    versioner = re.findall(r'\?v=([0-9a-zA-Z]+)', HTML)
+    assert versioner, 'Ingen ?v=<cacheversion> hittades i HTML'
+    unika = set(versioner)
+    assert len(unika) == 1, 'Flera olika cacheversioner: %r' % sorted(unika)
+    version = versioner[0]
+    assert version >= '20261123c', version
```

Kontext i HTML:

```
?v=20261125a
```

## AYT - prova
Status: OK

Nyckelord: passed.

Server startad via `bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1 MEJL_TRANSPORT=mock`:

```
NEON VAKEN 1.0
SERVER OK
```

Pytest-slutrad:

```
tests/test_entreprenor_bara_namn_591.py .....                            [ 71%]
tests/test_cacheversion_519.py ..                                        [100%]
======================== 7 passed, 1 warning in 16.49s =========================
```

Server stoppad.

## AYU - avslut
Status: OK

Nyckelord: SAMLAT.

Commit och push:

```
 1 file changed, 7 insertions(+), 2 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   0c74f8a..0bec146  main -> main
```

## Forslag
- Inget. Nasta steg enligt spec: deploy 633c (annan session).

HEAD main: 0bec1463adb0fb77d4333d2f3a94e4354da23873
origin/main: 0bec1463adb0fb77d4333d2f3a94e4354da23873
git branch --show-current: main
VPS ej kontrollerad.
SAMLAT
