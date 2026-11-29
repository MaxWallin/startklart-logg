# AVSLUTSRAPPORT Session 436 — Rivning: lagrum och villkor

## PU — baslinje, regelexpert, kartlaggning

Status: OK

Baslinje:
```
BASLINJE anvander HEAD bb246b122abd236163535a59ce9d14b6470158cb
BASLINJE OK
```

Regelexpertens svar sparade ordagrant i `output/granskning_regel/436.md`. Kort:
- (1) Rivningslov inom detaljplan = PBL 9 kap. 43 § (`pbl_2010_900.txt:2915-2922`), undantag 45 § (`:2933-2941`) och 46 §; utanfor = 44 § (omradesbestammelser/8 kap. 13 §).
- (2) Rivningsanmalan = PBF 6 kap. 1 § 1 "byggnadsarea som ar storre an 50,0 kvadratmeter" (`pbf_2011_338.txt:1481-1498`, Forordning 2025:979).
- (3) PBL 9 kap. 34 § galler INTE rivning. Rubriken "Bygglov nara grans eller jarnvag"; punkterna 1-4 listar bygglovspliktiga atgarder uttommande.

Kartlaggning (grep):
```
startklart/routes/rivning.py:18:from ..generators.situationsplan import min_dist_to_allman_vag
startklart/routes/rivning.py:270:            avstand_vag = min_dist_to_allman_vag(riva_poly, vagar)
startklart/routes/rivning.py:315:            _grans = _rr.las('pbl_9_34_grans')
startklart/actions/resolver.py:194:                      'bygglov vid uppförandet. Handlingar: kontrollplan för rivning, materialinventering.'
tests/test_lagrum_432.py:50:    r = resolve_legal_type('rivning', inom_detaljplan=False, area=100)
```
Enda testet som laser `resolve_legal_type('rivning')` ar `tests/test_lagrum_432.py:50` (pa Tillatna-raden). `tests/test_rivning_bedomning_227.py` laser UI-banner (legal_type-koden), inte den gamla reason-texten.

## PV — register och kod

Status: OK

Nyckelord: rivningslov.

Andringar:
```
 data/regler/_sparrar/kanda_forekomster.json | 302 ++++++++++++++--------------
 data/regler/pbf_6_1_anmalan_rivning.json    |   9 +-
 data/regler/rivningsregler.json             |  22 ++ (ny)
 startklart/actions/__init__.py              |   2 +-
 startklart/actions/resolver.py              |  43 ++--
 startklart/routes/rivning.py                |  15 --
 static/js/rivning.js                        |   2 +-
```

Resolverns rivningsgren (ny):
- `inom_detaljplan is None | area is None | area <= 0 → 'okand'` (be kunden kontakta kommunen).
- `inom_detaljplan is True → 'bygglov'` (PBL 9 kap. 43 § ur `rivningsregler.json`).
- `inom_detaljplan is False and area > 50.0 → 'anmalan'` (PBF 6 kap. 1 § ur `pbf_6_1_anmalan_rivning.json`).
- `inom_detaljplan is False and area <= 50.0 → 'lovfri'` (varken rivningslov eller rivningsanmalan).

Skanner-kor:
```
skrev /Users/max/StartKlart/data/regler/_sparrar/kanda_forekomster.json: 87 traffar
```

## PW — tester och bilder

Status: OK (med avvikelse: UI-logik i `rivning.js:renderBedomning` speglar inte area-troskeln — se bild 3 nedan).

Nyckelord: facit.

Pytest-slutrad (nya + berorda):
```
102 passed in 124.29s (0:02:04)
```
Berorda filer: `test_rivning_lagrum_436.py`, `test_lagrum_432.py`, `test_regelgaranti_434.py`, `test_regelregister.py`, `test_frontend_kontrakt.py`, `test_docs_storlek.py`, `test_resolver.py`, `test_rivning_bedomning_227.py`, `test_rivning_default_223.py`.

Bilder → `output/e2e_436/`:
```
      139697  rivning_bedomning_inom_plan.png
      136615  rivning_bedomning_utanfor_60kvm.png
      136516  rivning_bedomning_utanfor_40kvm.png
       66716  rivning_steg1_dator.png
```

Beskrivning av varje bild:
- `rivning_bedomning_inom_plan.png`: Steg 3 Bedomning, area 120, "Inom detaljplan" kryssad. Juridisk bedomning: "Rivningslov krävs" + "Inom detaljplan krävs rivningslov (ansökan till byggnadsnämnden). Beslutet är giltigt i 2 år. Startbesked krävs innan rivning påbörjas." Ingen avstandsvarning.
- `rivning_bedomning_utanfor_60kvm.png`: Area 60, "Inom detaljplan" avmarkerad. Juridisk bedomning: "Rivningsanmälan" + "Utanför detaljplan krävs rivningsanmälan när byggnadens area är större än 50 kvm. Handläggningstid normalt 4 veckor." Ny text utan "ursprungligen krävde bygglov". Ingen avstandsvarning.
- `rivning_bedomning_utanfor_40kvm.png`: Area 40, "Inom detaljplan" avmarkerad. UI visar FEL: fortfarande "Rivningsanmälan"-rutan med texten "större än 50 kvm", trots att arean ar 40. Backend-resolvern ger korrekt 'lovfri' (bevis: `test_rivning_utanfor_40_kvm_ger_varken_lov_eller_anmalan`). UI-logiken i `renderBedomning` laser inte arean, och `test_rivning_bedomning_227.py` (inte pa Tillatna-raden) kraver `'utanfor+inget' → 'anm'` oavsett area.
- `rivning_steg1_dator.png`: Steg 1 Fastighet i rivningsflodet, Kommun Täby, Trakt/Nummer tomma, "Sök fastighet"-knapp. Rent.

## PX — avslut

Status: OK

Commit:
```
[main 368fe6f] 436: rivning — ta bort avstandsvarning, ratta lagrum mot PBF 6:1 och PBL 9:43
 12 files changed, 458 insertions(+), 195 deletions(-)
```

Push:
```
To https://github.com/MaxWallin/StartKlart.git
   bb246b1..368fe6f  main -> main
```

Spegel:
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Server:
```
stoppad
```

Fallna kommandon (ur `output/granskning/436.md`):
- 2026-11-07T07:44:07Z exit=1 `lsof -iTCP:8000 -sTCP:LISTEN` — port 8000 fri, det ar forvantat (lsof exit 1 nar inget matchar).
- 2026-11-07T07:44:14Z exit=1 `git add ... output/e2e_436/` — `output/` ar i `.gitignore` sa bilderna lamnas under lokal mapp. Ny `git add` utan `output/`-pathen gick igenom.

Granska:
```
SKREV /Users/max/StartKlart/output/granskning/436.md
```

VPS: ej kontrollerad (ingen deploy).

## HEAD

```
HEAD lokalt:  368fe6f27ac0694ef66ecdbb5286e1d78841c8ea
origin/main:  368fe6f27ac0694ef66ecdbb5286e1d78841c8ea
VPS:          ej kontrollerad
```

## Forslag

1. Uppdatera `static/js/rivning.js:renderBedomning` sa den laser `rv-area` och ger 'fri' nar utanfor detaljplan + area ≤ 50. Kraver andring i `tests/test_rivning_bedomning_227.py` (ny parametrering med area) — ligger utanfor denna session.
2. Lagg till en "vet ej"-radio for `rv-plan` i rivnings-UI sa kunden kan uttrycka osakerhet om detaljplan, och lata bedomningen visa "kontakta kommunen"-texten (backend har redan grenen). Nytta: UI-text speglar den nya resolver-logiken fullt.
3. Hookens `_id_av_regelfil` returnerar `None` for `_sparrar/*.json`, vilket betyder att `Write` dit blockeras utan explicit undantag — men `scripts/bygg_kanda_forekomster.py` kan skriva dit via Python `open()`. Overvag att formalisera undantaget i hookens kod sa hooken speglar den tatt knutna kontrakten.
