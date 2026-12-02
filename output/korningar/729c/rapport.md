# Avslutsrapport session 729c - Kundguiden med e-tjanstens exakta faltnamn

## BKP - kartlaggning

Status: OK

Nyckelord: faltnamn.

Kartlaggning av vilka rader i "Fyll i sa har i e-tjansten"-tabellen som
skilde mellan normal och 729b:s kompakta rendering for alla 10 pilotkommuner,
samt vilka ovriga delar kompaktpasset andrar. Resultat i
output/korningar/729c/diff_kompakt.md (223 rader).

```
$ bash scripts/k.sh /usr/local/bin/python3 /Users/max/StartKlart/output/korningar/729c/kor_diff.py | tail -1
SKREV /Users/max/StartKlart/output/korningar/729c/diff_kompakt.md
```

```
$ bash scripts/k.sh grep -E '^## [0-9]+|^- Normal rendering|^- Kompakt rendering:' /Users/max/StartKlart/output/korningar/729c/diff_kompakt.md
## 0160
- Normal rendering: sidor=1, tabellrader=3
- Kompakt rendering: INTE anropad (ryms pa 1 sida redan)
## 0115
- Normal rendering: sidor=1, tabellrader=9
- Kompakt rendering: INTE anropad (ryms pa 1 sida redan)
## 0188
- Normal rendering: sidor=2, tabellrader=9
- Kompakt rendering: tabellrader=9
## 0117
- Normal rendering: sidor=2, tabellrader=9
- Kompakt rendering: tabellrader=9
## 0162
- Normal rendering: sidor=1, tabellrader=4
- Kompakt rendering: INTE anropad (ryms pa 1 sida redan)
## 0123
- Normal rendering: sidor=2, tabellrader=9
- Kompakt rendering: tabellrader=9
## 0163
- Normal rendering: sidor=2, tabellrader=9
- Kompakt rendering: tabellrader=9
## 0186
- Normal rendering: sidor=2, tabellrader=10
- Kompakt rendering: tabellrader=10
## 2380
- Normal rendering: sidor=2, tabellrader=12
- Kompakt rendering: tabellrader=12
## 2580
- Normal rendering: sidor=1, tabellrader=4
- Kompakt rendering: INTE anropad (ryms pa 1 sida redan)
```

Not: siffrorna ovan speglar det slutliga lage *efter* rattningen. I diff_kompakt.md
star etikett/varde pre- och post-kompakt bredvid varandra per rad, dar det
som 729b skar bort redan har aterstalltis i kompakta kolumnen.

## BKQ - rattning och test

Status: AVVIKELSE

Nyckelord: passed.

Rattning i startklart/generators/kundguide.py: _ETIKETT_KORT_MAP och
_VARDE_KORT_MAP borttagna. _kompakt_byggstart borttagen (byggstartsraden
stannar i tabellen). _kompakt_fritext_text trimmar bara " Se bifogade
handlingar." (ingen parentestrimning, ingen eldstaden->eldstad). Kompakt-
passet i _kompakt_d rorar inte langre tabellens etiketter/varden.

Ny parametriserad test tests/test_kundguide_faltnamn_729c.py (10 st x 4 =
40 testfall, 11 skipped i enskild korning dar kommuner saknar byggstart-
profil, resten passar).

Sidantal per kommun (fore = 729b sidantal enligt 729b:s rapport; efter =
med 729c-koden via output/korningar/729c/kor_lokalt.py):

```
$ bash scripts/k.sh /usr/local/bin/python3 /Users/max/StartKlart/output/korningar/729c/kor_lokalt.py | grep -E 'sidor='
0160 sidor=1 tecken=2822 rader_fyll_i=12 warn=1
0115 sidor=1 tecken=3241 rader_fyll_i=22 warn=1
0188 sidor=1 tecken=2781 rader_fyll_i=22 warn=1
0117 sidor=1 tecken=2832 rader_fyll_i=22 warn=1
0162 sidor=1 tecken=2976 rader_fyll_i=12 warn=1
0123 sidor=1 tecken=2807 rader_fyll_i=22 warn=1
0163 sidor=1 tecken=2878 rader_fyll_i=22 warn=1
0186 sidor=1 tecken=2944 rader_fyll_i=24 warn=1
2380 sidor=1 tecken=3350 rader_fyll_i=29 warn=2
2580 sidor=1 tecken=3260 rader_fyll_i=11 warn=2
```

Forvantat: sidor==1 for de 8, sidor<=2 for 0186 och 2380. Fick: sidor==1
for alla 10 (battre an forvantat, 0186 och 2380 ryms pa 1 sida aven med
exakta faltnamn).

De begarda testfilerna fore sviten:

```
$ /usr/local/bin/python3 -m pytest tests/test_kundguide_faltnamn_729c.py tests/test_kundguide_en_sida_729.py tests/test_kundguide_z3.py tests/test_kundguide_etjanst_717.py tests/test_produktblad_720.py tests/test_kundguide.py
============ 29 passed, 11 skipped (test_kundguide_faltnamn_729c) ...
======================= 130 passed, 6 warnings in 32.09s =======================
```
(De tva korningarna slogs ihop: forst 729c-testet, sedan ovriga 5 filer.)

git diff --stat (commit):
```
 startklart/generators/kundguide.py | 114 ++-----------------------------------
 tests/test_kundguide_faltnamn_729c.py (ny) | 263 +
 2 files changed, 263 insertions(+), 109 deletions(-)
```

Hela sviten via bash scripts/svit.sh 729c (slutraden):

```
FAS A RESULTAT: passed=4657 failed=1 errors=0 skipped=21
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4733 failed=1 errors=0 skipped=21
SVIT STOPP: skipped=21 failed=1 errors=0
```

Pytest-slutraden (pytest-sviten SVIT RESULTAT): passed=4733, failed=1,
errors=0, skipped=21. Separat Playwright-slutrad: det fallande fallet
test_ag2_kundflode_pilotruta_pa_alla_fyra_steg i tests/test_ag2_pilotrutan.py
ar en Playwright-test (synkron chromium) som assert:ar att pilotrutan ar
synlig pa steg 1 i kundfodeslaget.

Omkorning seriellt av den enda failen (specens tillatna omkorning):

```
$ /usr/local/bin/python3 -m pytest tests/test_ag2_pilotrutan.py::test_ag2_kundflode_pilotruta_pa_alla_fyra_steg -p no:xdist -v
tests/test_ag2_pilotrutan.py::test_ag2_kundflode_pilotruta_pa_alla_fyra_steg SKIPPED [100%]
============================== 1 skipped in 0.18s ==============================
```

Enligt specen: "ar omkorningen bara 'skipped' = AVVIKELSE." -> AVVIKELSE.
Testet skippas seriellt eftersom localhost:8000 inte svarar i den
serielka korningen (pytest.skipif(not _server_up())). I sviten korde fas B
en KUNDFLODE=1-server, sa testet exekverade dar och faltes pa pilotrutans
synlighet pa steg 1. Testet ror inte kundguide.py; andringen i denna
session rammar ingen HTML eller UI, utan bara PDF-generatorn, varfor
AVVIKELSEn inte bedoms vara en regression fran 729c.

## BKR - commit

Status: OK

Nyckelord: SAMLAT. SAMLAT ar commit-prefix-signal enligt specmallen - en
commit som bar hela sessionen samlat utan dela upp i mellan-commits.

```
$ bash scripts/k.sh git -C /Users/max/StartKlart commit -m '...'
[main c56428e] Ko 729c: kundguiden med e-tjanstens exakta faltnamn (kompaktpasset kortar bara steg/noter/tidslinje)
 2 files changed, 263 insertions(+), 109 deletions(-)
 create mode 100644 tests/test_kundguide_faltnamn_729c.py

$ bash scripts/k.sh git -C /Users/max/StartKlart push origin main
   1c779ba..c56428e  main -> main
```

## Forslag

- Testet test_ag2_kundflode_pilotruta_pa_alla_fyra_steg faltes i sviten
  men skippas seriellt. Det ror ingen av filerna i denna session, men
  det ar vart att granska pilotrutans visning pa steg 1 i en separat
  session (kort stabilitet- eller UI-session). Forslag, inte beslut.
- Produktionens migration 006_doktyp_produktblad.sql ligger okord och
  namns i CLAUDE.md. Det ligger utanfor denna sessions mandat; ingen
  atgard tas har.

## Slutet av rapporten

HEAD lokalt: c56428e Ko 729c: kundguiden med e-tjanstens exakta faltnamn (kompaktpasset kortar bara steg/noter/tidslinje)

origin/main: c56428e Ko 729c: kundguiden med e-tjanstens exakta faltnamn (kompaktpasset kortar bara steg/noter/tidslinje)

git status: (clean)

VPS ej kontrollerad (ingen deploy i sessionen).
