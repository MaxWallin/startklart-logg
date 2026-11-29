# Kort granskning session 436

## COMMITS
368fe6f 436: rivning — ta bort avstandsvarning, ratta lagrum mot PBF 6:1 och PBL 9:43

## FALLNA KOMMANDON
- 2026-11-07T07:44:07Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN
- 2026-11-07T07:44:14Z exit=1 git add data/regler/_sparrar/kanda_forekomster.json data/regler/pbf_6_1_anmalan_rivning.json data/regler/rivningsregler.

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_lagrum_432.py (HEAD)
  - gammal: assert 'gr\\u00e4nsen' in kallsrc or 'gr\u00e4nsen' in kallsrc
  + ny: assert 'varning_vag' not in kallsrc
- Write tests/test_rivning_lagrum_436.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## PU — baslinje, regelexpert, kartlaggning
Status: OK
## PV — register och kod
Status: OK
## PW — tester och bilder
Status: OK (med avvikelse: UI-logik i `rivning.js:renderBedomning` speglar inte area-troskeln — se bild 3 nedan).
## PX — avslut
Status: OK

## FORSLAG
1. Uppdatera `static/js/rivning.js:renderBedomning` sa den laser `rv-area` och ger 'fri' nar utanfor detaljplan + area ≤ 50. Kraver andring i `tests/test_rivning_bedomning_227.py` (ny parametrering med area) — ligger utanfor denna session.
2. Lagg till en "vet ej"-radio for `rv-plan` i rivnings-UI sa kunden kan uttrycka osakerhet om detaljplan, och lata bedomningen visa "kontakta kommunen"-texten (backend har redan grenen). Nytta: UI-text speglar den nya resolver-logiken fullt.
3. Hookens `_id_av_regelfil` returnerar `None` for `_sparrar/*.json`, vilket betyder att `Write` dit blockeras utan explicit undantag — men `scripts/bygg_kanda_forekomster.py` kan skriva dit via Python `open()`. Overvag att formalisera undantaget i hookens kod sa hooken speglar den tatt knutna kontrakten.
