# Kort granskning session 749

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-12-02T18:40:36Z exit=1 python3 -m pytest tests/test_kundguide_fasB_742.py tests/test_kundguide_fasB_743.py tests/test_kundguide_fasB_744.py tes
- 2026-12-02T19:17:56Z exit=1 python3 -m pytest tests/test_cacheversion_519.py -v

## SVITEN
- 2026-12-02T19:14:43Z  21 skipped (hel svit)
- 2026-12-02T19:16:38Z  21 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Edit tests/test_kundguide_fasB_742.py (HEAD)
  - gammal: assert rubrik == 'Granska och skicka in', (
  + ny: assert rubrik == 'Granska och klicka Slutf\u00f6r', (
- Edit tests/test_kundguide_fasB_742.py (HEAD)
  - gammal: assert es.get('byggstart') is None
  + ny: assert b.get('placering') == 'ovrig_information', (
- Edit tests/test_kundguide_fasB_743.py (HEAD)
  - gammal: assert sista.get('rubrik') != 'Klicka Ans\u00f6k', (
  - gammal: assert 'Ans\u00f6k' not in text, (
  + ny: assert sista.get('rubrik') == 'Klicka Ans\u00f6k', (
- Edit tests/test_kundguide_fasB_744.py (HEAD)
  - gammal: assert 'skickas direkt' in text, (
  - gammal: assert 'ingen granskningssida' in text, (
  + ny: assert 'skickas direkt' in text, (
- Write tests/test_kundguide_fasB_749.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BMO - profilerna (D)
Status: OK
## BMP - kundguiden (T)
Status: OK
## BMQ - tester, commit
Status: STOPP (pre-existing svit-fail; commit ej utford)

## FORSLAG
Till Max, i prioritetsordning:
1. **Pre-existing cacheversion-bug fran 748**: `static/index.html` har `?v=20261128a` men 748:s commit a521acf andrade `static/js/pilot.js`, `static/js/ui.js` m.fl. Behovs bump: `?v=20261128a` -> `?v=20261202a` i alla fem rader (css/main.css, js/pilot.js, js/ui.js, js/api.js, js/map.js) + ev. fler. Inte i 749:s tillatna fillista; foreslar separat 749b-prompt eller att 749:s fillista utokas sa kan commit utforas.
2. **749-commiten vantar pa gront**: Nar cacheversion ar fixad kan commit "Ko 749: Fas B efter kartlaggningens komplettering (0184, 0183, 0139)" skapas med 11 filer (10 modified + 1 untracked test).
3. **0184 Mina ombud-steget ej fullt kartlagt**: Kartlaggningen namner fragan pa Sammanfattningssidan men vilket steg den dyker upp pa en logik-niva ar inte belagt. Nasta BankID-session kan bekrafta om fragan visas (den visas t.ex. bara nar sokanderoll = Privatperson?). Villkorad formulering 'Om den visas' tacker fallet.
4. **0183/0139 byggstart visades 2026-12-01 men inte 2026-12-02**: Villkorad post i profilen tacker bada tillstanden. Om nasta BankID-session kan se villkoret (t.ex. 'bara om Enbostadshus') kan profilen berika faltet med `villkor: "..."`-nyckel.
5. **Pymupdf-import-varning i gen_guides-helper**: `fitz` deprecated, anvand `pymupdf`. Helper-script, inte produktion; kan uppdateras senare.
