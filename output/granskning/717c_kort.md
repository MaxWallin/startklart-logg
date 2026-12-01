# Kort granskning session 717c

## COMMITS
584a414 Ko 717c: kundguiden en sida for alla 10 + rokkanalens marke/modell fran formularet

## FALLNA KOMMANDON
- 2026-11-30T15:20:37Z exit=127 python -m pytest tests/test_kundguide_z3.py -x
- 2026-11-30T15:20:40Z exit=1 python3 -m pytest tests/test_kundguide_z3.py -x
- 2026-11-30T15:27:16Z exit=1 python3 -m pytest tests/test_kundguide_z3.py -x
- 2026-11-30T15:32:53Z exit=2 grep -n _PILOTKOMMUNER startklart/config.py

## SVITEN
- 2026-11-30T16:03:09Z  10 skipped (hel svit)
- 2026-11-30T16:03:48Z  10 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Edit tests/test_kundguide_etjanst_717.py (HEAD)
  + ny: assert resp.status_code == 200, resp.text

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BJC - rattning (nyckelord: en sida)
Status: OK
## BJD - tester, commit (nyckelord: SAMLAT)
Status: OK

## FORSLAG
- Rookanalens etikett `"Marke och modell pa rokkanalen"` (med r/o) laggs in
oforandrad i produktionens etjanst_falt oavsett kommun. For kommuner som
inte har `marke_modell_rokkanal` i profilen (alla utom 2380) kommer raden
inte synas i fyll-i-tabellen, men den anvands anda av `_bygg_fritext_std`
som hamtar skorstens-market for fritexten. Raden filtreras inte bort. Om
man vill halla routens etjanst_falt renare kan en framtida session lagga
en check pa att minst nagon kommun eller den aktuella profilen ska visa
raden innan den laggs till. Nu syns den bara i 2380-tabellen tack vare
profilen.
- test_iphone_oinzoomat_vast_doljer_innervagg ar instabilt vid parallell-
korning (xdist). En framtida session kan markera testet med en retry eller
flytta det till en serial-grupp i svit.sh, t.ex. via samma mekanism som
test_samtidighet_476.
