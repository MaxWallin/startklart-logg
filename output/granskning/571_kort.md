# Kort granskning session 571

## COMMITS
c31fa72 Kommunprofiler steg 1: profilformat + loader, pilotkommunerna flyttade utan beteendeandring (571)

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_kommunprofil_571.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ANV — kartlaggning och baslinje
Status: OK
## ANW — profilformat och loader
Status: OK
## ANX — sparrtest
Status: OK
## ANY — tester och avslut
Status: OK

## FORSLAG
- Steg 2: synka `static/js/kommuner.js:297` PILOTKOMMUNER mot profilernas pilot=true (bygg vid startup eller statisk JSON).
- Steg 2: flytta if-kedjorna i `startklart/mejl/innehall.py::steg_lista` / `sokanderoll_steg` till profil `steg`-struktur.
- Steg 2: dynamisera `PILOTKOMMUNER_TEXT` ur `PILOTKOMMUNER` + `KOMMUNNAMN` sa att tre duplikat (config, test_pilotkommuner_180, test_etjanst) faller till en.
```
HEAD lokalt (main):  c31fa72fa64717a1ca879fa8b07cc964a8ea373f
origin/main EFTER push:  c31fa72fa64717a1ca879fa8b07cc964a8ea373f
```
VPS ej kontrollerad.
SAMLAT: OK
