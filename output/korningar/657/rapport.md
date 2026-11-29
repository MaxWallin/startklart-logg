# Session 657 — Pilotkontrollen datadriven ur kommunprofilerna

## BCI — kartlaggning

Status: OK

1. git status ren pa main, git pull --ff-only:

```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

```
Already up to date.
```

2. grep -rn 'MATRIS' scripts/ tests/ startklart/ — traffar:

```
scripts/pilotklart.py:28:MATRIS: dict[str, dict[str, Any]] = {
scripts/pilotklart.py:241:    krav = MATRIS.get(kod, {})
scripts/pilotklart.py:322:    krav = MATRIS.get(kod, {})
scripts/pilotklart.py:324:        return ['Okand kommun_kod i MATRIS: %s' % kod]
scripts/pilotklart.py:408:    krav = MATRIS.get(kod, {})
scripts/pilotklart.py:592:    print('K\u00f6r kontroll f\u00f6r %d kommuner...' % len(MATRIS))
tests/test_pilotklart.py:22:    MATRIS,
tests/test_pilotklart.py:37:    assert set(MATRIS.keys()) == {'0115', '0117', '0160', '0162', '0188'}
```

(plus ovriga traffar i tests/test_pilotklart.py pa same MATRIS-import)

las_profil: `startklart/kommuner/profil.py:63:def las_profil(kod):`. Profiler i `startklart/data/kommuner/`.

Kommunkoder med profil (11 st, exkl `_grund`):

```
0115.json 0117.json 0123.json 0160.json 0162.json 0163.json
0186.json 0188.json 2321.json 2380.json 2580.json
_grund.json
```

3. MATRIS ligger i `scripts/pilotklart.py` (testverktyg). Inte i `startklart/` eller `static/`. Ingen STOPP.

Nyckelord: MATRIS.

## BCJ — andring och test

Status: OK

1. Lade till funktion `profil_kommuner()` i `scripts/pilotklart.py` som bygger lista (kod, namn) ur `alla_profiler()` (exkl `_grund`). Bytte `len(MATRIS)` i `main()` mot `len(profil_kommuner())`. Behall `MATRIS`-struktur for de 5 pilotkommunerna (detaljmatris); `test_pilotklart.py` las enda `MATRIS` och skulle brytas av helt borttagen 5-nyckels-dict (`tests/test_pilotklart.py:37`), spec forbjuder andring av befintliga tester.

Diff:

```
+def profil_kommuner() -> list[tuple[str, str]]:
+    '''Returnerar lista (kod, namn) byggd ur startklart/data/kommuner/, exkl _grund.'''
+    from startklart.kommuner.profil import alla_profiler
+    return [(kod, profil.get('namn', kod))
+            for kod, profil in sorted(alla_profiler().items())]
...
-    print('K\u00f6r kontroll f\u00f6r %d kommuner...' % len(MATRIS))
+    print('K\u00f6r kontroll f\u00f6r %d kommuner...' % len(profil_kommuner()))
```

2. Ny testfil `tests/test_pilotkontroll_657.py` (6 tester):
- minst 11 entries,
- innehaller alla profilfiler i startklart/data/kommuner/,
- innehaller 2380 och 2580,
- utelamnar `_grund` och `grund`,
- namn: 2380 = Ostersund, 2580 = Lulea, 0115 = Vallentuna,
- varje entry ar tuple (kod 4 siffror, namn ej tom).

3. Lokal korning av pilotkontrollen (TestClient + mock, ingen produktion):

```
Kör kontroll för 11 kommuner...
...
Totalt: 5/11 PASS
rapport.txt -> /tmp/pilotklart_657/rapport.txt
kontroll.pdf -> /tmp/pilotklart_657/kontroll.pdf
```

Pytest ny testfil:

```
......                                                                   [100%]
6 passed in 0.26s
```

Pytest befintlig testfil som importerar pilotkontrollen (`tests/test_pilotklart.py`):

```
...............................                                          [100%]
31 passed, 1 warning in 8.83s
```

Bada grona.

4. Commit pa main och git push origin main:

```
[main 89fafdb] Ko 657: pilotkontrollen datadriven ur profilerna
 2 files changed, 64 insertions(+), 1 deletion(-)
 create mode 100644 tests/test_pilotkontroll_657.py
```

```
To https://github.com/MaxWallin/StartKlart.git
   3b1769e..89fafdb  main -> main
```

Nyckelord: SAMLAT.

## Forslag

- `MATRIS` har fortfarande 5 kommuners detaljkontroller. De 6 nya profilerna (0123, 0163, 0186, 2321, 2380, 2580) ger `Okand kommun_kod i MATRIS` + FAIL i kor_kontroll fast testfastighet finns i CSV. For att "nya kommuner kommer med automatiskt" aven i kontrollen (inte bara i rakningen) behover `valider_svar`/`kor_kontroll` ocksa oppnas mot profilerna, eller `MATRIS` byggas ur profilerna med detaljerna i kommunprofilen. Det kraver andring i `tests/test_pilotklart.py:37` (som laser specifika 5 nycklar) och ligger darmed utanfor denna sessions tillatna andringsyta.

## HEAD

- HEAD main: `89fafdb996dfbec484207315226ae944d2882cde`
- origin/main: `89fafdb996dfbec484207315226ae944d2882cde`
- git status: `nothing to commit, working tree clean`
- VPS ej kontrollerad.

SAMLAT
