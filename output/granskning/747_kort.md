# Kort granskning session 747

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-12-02T16:07:23Z exit=1 python3 /Users/max/StartKlart/scripts/pilotklart.py --alla --ut /Users/max/StartKlart/output/korningar/747/pilotklart

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_kommunprofil_571.py (HEAD)
  - gammal: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '232
  + ny: assert set(profiler.keys()) == {
- Edit tests/test_kommunprofil_571.py (HEAD)
  - gammal: assert list(PILOTKOMMUNER) == ['0115', '0117', '0160', '0162', '0188', '0123', '0163', '0186', '2321
  + ny: assert list(PILOTKOMMUNER) == [
- Edit tests/test_rivning_pilot_223.py (HEAD)
  - gammal: assert sorted(PILOTKOMMUNER) == ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '23
  + ny: assert sorted(PILOTKOMMUNER) == [

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BMI - pilot pa
Status: OK (filandringar) / EJ KORD (formular-kontroll i browser)
## BMJ - pilotkontroll pa riktigt
Status: STOPP - 5 FAIL i Fas B-kommunerna. Rotorsaken ligger i filer utanfor tillatna listan.
## BMK - tester, commit
Status: EJ KORD (STOPP fore commit per BMJ-utfallet och spec-regeln "FAIL: ... ratta bara inom tillatna filer, annars STOPP fore commit och Forslag.").

## FORSLAG
Till Max, i prioritetsordning:
1. Spec/kod-konflikt matchar inte riktig generering.
- `startklart/data/kommuner/_grund.json:84` `"max_mb": "kalla_saknas"` kastar TypeError i `rules/bilagor.py:88` sa fort nagon kommun saknar eget `max_mb`. Antingen rattas detta till numeriskt vardet eller `null`, eller sa gors `rules/bilagor.py:66` robust (isinstance numerisk innan jamforelse). Innan dess kan 0139/0183/0187 inte passera pilotkontrollen. Lagg till i nasta spec "Regelandring godkand" eller tillat bilagor.py-andring.
- `startklart/data/kommuner/0191.json:60` `"format": "en_handling_per_fil"` och `0380.json:77` `"format": "ensidiga"` ar okanda for `rules/bilagor.py:bygg_bilagor`. Dessa borde antingen flyttas till en separat profil-metadata-nyckel eller kompletteras med en `format` ur set {separata, samlad, bada}. Innan dess inkluderas 0191/0380 inte korrekt i /api/generate/eldstad-flodet.
2. Prompten saknar "Till\u00e5tna test\u00e4ndringar:"-rad. Spec 747 skriver att testforvantningar ska foljas, men hook blockerar assert-andringar utan explicit prompttillstand. Nasta prompt bor innehalla: `Till\u00e5tna test\u00e4ndringar: tests/test_kommunprofil_571.py, tests/test_rivning_pilot_223.py, tests/test_pilotkommuner_180.py, tests/test_etjanst.py, tests/test_pilotklart_fasB_746.py, tests/test_kundguide_fasB_745.py, tests/test_kommunnamn_241.py, tests/test_kommunprofil_2321_615.py`. (`tests/fixtures/kommunprofil_baslinje_571.json` ar inte en pyfil och behover inte list.)
3. Omstart-prompt: nar 1+2 ar atgardade kan pilotkontroll ko exakt enligt 747-spec plus bilagor-ratting. Dagens arbetande tree innehaller alla BMI-delar men ingen commit.
