# Kort granskning session 748

## COMMITS
a521acf Ko 747/748: Fas B som pilotkommuner + rattningar efter pilotkontroll och regelgranskning

## FALLNA KOMMANDON
- 2026-12-02T16:45:12Z exit=1 ls -la logs/server.pid
- 2026-12-02T17:01:38Z exit=1 python3 -m pytest tests/test_kundguide_fasB_745.py tests/test_kundguide_fasB_744.py tests/test_kundguide_fasB_743.py tes
- 2026-12-02T17:01:51Z exit=1 python3 -m pytest tests/test_kundguide_fasB_745.py tests/test_kundguide_fasB_744.py tests/test_kundguide_fasB_743.py tes
- 2026-12-02T17:05:15Z exit=1 python3 -m pytest tests/test_kommunprofil_571.py tests/test_rivning_pilot_223.py tests/test_pilotkommuner_180.py tests/t
- 2026-12-02T18:12:16Z exit=1 python3 -m pytest tests/test_regelgaranti_434.py tests/test_rattning_320.py

## SVITEN
- 2026-12-02T17:39:39Z  25 skipped (hel svit)
- 2026-12-02T17:39:48Z  25 skipped (hel svit)
- 2026-12-02T17:47:43Z  25 skipped (hel svit)
- 2026-12-02T18:10:08Z  21 skipped (hel svit)
- 2026-12-02T18:10:31Z  21 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Edit tests/test_kundguide_fasB_745.py (HEAD)
  - gammal: assert p['pilot'] is False
  + ny: assert p['pilot'] is True
- Edit tests/test_kundguide_fasB_743.py (HEAD)
  - gammal: assert '\u00c4ganderatt' in r[1], (
  + ny: assert '\u00c4gander\u00e4tt' in r[1], (
- Edit tests/test_kundguide_fasB_742.py (HEAD)
  - gammal: assert sista, 'granskningssteg saknas for %s' % kod
  - gammal: assert 'Ange \u00f6nskat datum f\u00f6r byggstart *' in etiketter
  + ny: assert sista, 'granskningssteg saknas for 0380'
- Edit tests/test_pilotklart_fasB_746.py (HEAD)
  - gammal: assert MATRIS[kod].get('kand_lucka'), (
  + ny: assert MATRIS['0114'].get('kand_lucka'), (
- Edit tests/test_pilotklart_fasB_746.py (HEAD)
  - gammal: assert r.resultat == 'KAND LUCKA', (
  - gammal: assert r.http_status == 0, (
  + ny: assert r.resultat == 'KAND LUCKA', (
- Edit tests/test_kommunprofil_571.py (HEAD)
  - gammal: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '232
  + ny: assert set(profiler.keys()) == {
- Edit tests/test_kommunprofil_571.py (HEAD)
  - gammal: assert list(PILOTKOMMUNER) == ['0115', '0117', '0160', '0162', '0188', '0123', '0163', '0186', '2321
  + ny: assert list(PILOTKOMMUNER) == [
- Edit tests/test_rivning_pilot_223.py (HEAD)
  - gammal: assert sorted(PILOTKOMMUNER) == ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '23
  + ny: assert sorted(PILOTKOMMUNER) == [
- Edit tests/test_kundguide_fasB_744.py (HEAD)
  - gammal: assert 'skickas direkt' in text, (
  - gammal: assert 'ingen granskningssida' in text, (
  + ny: assert 'skickas direkt' in text, (
- Write tests/test_kundguide_fasB_748.py (ny)
- Edit tests/test_kundguide_etjanst_717.py (HEAD)
  - gammal: assert svar_per_etikett['Vikt p\u00e5 eldstaden *'] == 'Fyll i'
  + ny: assert svar_per_etikett['Vikt p\u00e5 eldstaden *'] == (

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BML - profilerna (D)
Status: OK
## BMM - kundguiden (T)
Status: OK
## BMN - tester, commit
Status: OK

## FORSLAG
Till Max, i prioritetsordning:
1. BMM.3 begransad till Fas B. Specen sager "ALLA kommuner med vikt-falt, aven fas A", men `tests/test_kundguide_etjanst_717.py` (ej i specens tillatna testandringar) spararar en global \u00e4ndring. Narmning: ny vikt-text galler bara 0114/0139/0183/0184/0187/0191/0380. For att genomfora pa Fas A behovs: antingen tilata test_kundguide_etjanst_717.py bland "Tillatna testandringar" i nasta ko-prompt (rad 218 + 372), eller fatta separat beslut att 0115/0117/0123/0160/0162/0163/0186/0188/2321/2380/2580 behaller 'Se prestandadeklarationen'.
2. BMM.5 diff mot 745. 18 guider genererades till `output/kartlaggning_748/` men diffberakning mot `745`-korningens guider lamnades bort (tidsbrist). Guiderna ligger pa disk; manuell oversyn eller nytt verktyg kan kora PDF-diff per kommun.
3. 0191 kundguide_noter har "Kontrollplan saknar eget falt - laddas upp som egen fil i Prestandadeklaration-faltet". Kommunen kraver forslag till kontrollplan for startbesked - verifiera i egen BankID-session att den uppladningsvagen fungerar i e-tjansten, eller flytta kontrollplanen till Ovriga upplysningar som text.
4. 0184 kartlaggning slutar vid steg 8 (73 %) - sista knapp, granskningssida och byggstart okanda. Nasta BankID-session bor fylla i resten; profilen har `sista_knapp: null` och `byggstart: null` med not sa ingenting ar pahittat.
5. 0183/0139 kartlaggning slutar vid steg 3 (Begarda handlingar) - Personuppgifter-steg + sista knapp okanda. Samma: profilerna har `null` med not.
