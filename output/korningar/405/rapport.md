# AVSLUTSRAPPORT — Session 405

Rapportrad: LA, LB, LC.

## LA — Kontrollplanen

Bara läsning. BASLINJE OK, HEAD vid start = `26993fd46c25f7ef43b1e01569fdfa94073fb792`.

```
$ bash scripts/k.sh python3 scripts/baslinje.py
BASLINJE anvander HEAD 26993fd46c25f7ef43b1e01569fdfa94073fb792
BASLINJE OK
```

Generator `startklart/generators/kontrollplan_eldstad.py` (208 rader, rena ASCII-escapes). Struktur:

```
_POINTS_ALLTID         10 rader  (:8-69)   fält: (text, metod, kontrollant, kontroll_mot)
_POINTS_UTANPALIGGANDE  2 rader  (:71-84)  lagts till bara nar rokkanal_typ == 'utanpaliggande'
2 vaningar + overvaning 1 rad    (:139-145) 'Rokkanalens genomforing i bjalklag' / Visuellt / E / BBR 5:4251
Kolumner (_COLS/_HEADERS :92-96)
    'Kontrollpunkt | Kontrollmetod | Kont. | Kontroll mot (BBR) | Sign. | Datum'
Fotrad PBL (:116): 'Enligt PBL 10 kap. 6-8 paragraferna'
Fotnot (:164-166) : 'Sotarbesiktning (skorstensfejarmastare) kravs innan ...'
Signeringsdel     : bara signaturrader=True (routes/slutbesked.py:107-112).
```

Rader per `rokkanal_typ` (eldstadsflödet, `routes/eldstad.py:855-861`): invändig/befintlig = 10 (+1 övervåning); utanpåliggande = 12 (+1 övervåning).

Anrop från koden (grep):
```
startklart/routes/eldstad.py:855   huvudanrop, filnamn kontrollplan_eldstad.pdf
startklart/routes/slutbesked.py:107 slutbeskedsflodet, signaturrader=True
startklart/merge.py:25             'kontrollplan_eldstad.pdf': 'Kontrollplan eldstad'
startklart/mejl/upload.py:21,35    guide/mejl-etikett 'Kontrollplan'
startklart/rules/bilagor.py:11     logisk nyckel -> filnamnsmonster
static/js/eldstad.js:2507          resultatsidans handlingslista
```

Alla fem pilotkommuner får samma kontrollplan — ingen per-kommun-switch.

Tester som binder innehåll (grep `Takskyddsanord|Skorstenh|kontrollplan_ifylld`):
```
tests/test_eldstad_bristlista.py:302-336  utanp  -> maste innehalla 'Takskyddsanordningar' och 'Skorstenh'
tests/test_eldstad_bristlista.py:322-336  invandig -> 'Takskyddsanordningar' far INTE finnas
tests/test_eldstad_bristlista.py:266-299  API-propagation av rokkanal_typ
tests/test_beteckning.py:84-91            'Taby Lahall 12:9' i PDF
tests/test_slutbesked.py:60,112,116,120-135  kontrollplan_ifylld.pdf, %PDF-start
```

Grep på `'BBR'`, `'5:42'`, `'Kontroll mot'` i `tests/` → inga träffar; inget test bevakar BBR-strängarna eller kolumnrubriken. Grep på rad-räknande tester för kontrollplan → inga träffar.

Jämförelse Nuvarande | Facit | Åtgärd (full tabell i `output/spec/405_kartlaggning_resultat.md`). Sammanfattning:
```
Facit 7 punkter, hela kolumnen 'Kontroll mot (BBR)' byts till BFS 2024:7 / BFS 2024:8.
Kontrollant: Egenkontroll / Skorstensfejartekniker (BH/E/S i dag).
Metod: Okulär/Matning / Prestandadeklaration / Besiktning.
Extra kolumn: 'Eventuell anmarkning'.
Huvudruta: 'Syftet med kontrollplanen ar ...' + 'En kontrollplan ska utformas med hansyn till ...'.
Slutbeskedsdel for alla flodet (idag bara slutbeskedsflodet via signaturrader=True).
Facit fotnot: 'BFS = Boverkets forfattningssamling. Boverkets nya byggregler finns pa Boverkets webbsida.'
Tilluft, Tathetsprovning, Installation enl. tillverkarens anvisningar -> SAKNAS i facit.
Facit pkt 6 (Utslapp av forbranningsgaser, Prestandadeklaration, BFS 2024:8 9 kap 3 paragrafen) -> SAKNAS i var kontrollplan.
Facit pkt 7 (Godkant sakkunnighetsintyg, Skorstensfejartekniker) ersatter var 'Besiktning av skorstensfejarmastare'.
Facits paragrafer i BFS 2024:7/8 har inte verifierats mot Boverkets text annu (status i facitfilen).
```

`kontrollplan_rivning.py`:124 har bara `'Enligt PBL 10 kap. 6-8 paragraferna'`, inga BBR/BFS-hänvisningar.

Status: OK.

## LB — Skorstenshöjden

Bara läsning + lokal beräkning (ingen server, inga tester kördes utöver docs_storlek).

Default `skorsten_over_nock_m=1.0` hårdkodad:
```
static/index.html:845,852       value='1,0' + rubrik '...1,0 m (standard)'
static/js/eldstad.js:3516-3518   isNaN -> n = 1.0
startklart/routes/eldstad.py:499,1353  '1.0 if _son is None else _son'
startklart/generators/fasadritning.py:92  validering 0.3 <= over <= 3.0
startklart/routes/eldstad.py:293  _validera_fasad_falt samma grans
```

Beräkning i `startklart/generators/fasadritning.py`:
```
:91,485,540,590  over = float(d['skorsten_over_nock_m'])
:495,549,690     sk_topp = nock + over
:204-215         _takbelaggning_hojd(takform, bredd, vagg, nock, sy) -> takytans hojd
                                 vid skorstenens bredd 0.5 m; straddlar nock ger nock.
:691-695         skorsten_over_takbelaggning_m = round(nock + over - _tb, 2)
:195-197         _matt_v_right skriver 'Skorsten over takbelaggning X m'
:526,573         rita_tb=True for valmat (langsida) och sadeltak/pulpettak/valmat (gavel)
```

`takplansritning.py` saknar helt referenser till skorstenshöjd. Kundguide nämner inte höjden. `rules/fasad.py` har ingen NVI-regel.

Tester som binder 1,0 (grep `skorsten_over_nock_m`):
```
tests/test_fasadritning_y4.py:16, 155-162    fixture + ValueError vid 0.2 / 3.5
tests/test_fasadritning_vy138.py:67          fixture
tests/test_fasadritning_z5.py:17             fixture
tests/test_fasadritning_ab134.py:14          fixture
tests/test_fasadritning_aa.py:88             fixture
tests/test_fasadritning_skorsten_langsida.py:23       fixture
tests/test_fasadritning_skorsten_bas_langsida.py:24   fixture
tests/test_ag3_pulpettak_gavel.py:32,86      fixture
tests/test_ad_fasad_136.py:52,74,107         fixture
tests/test_fasad_takbelaggning_326.py:15     'skorsten_over_takbelaggning_m' beraknas
tests/test_fasad_takbel_placering_330.py:22,41,82  laser d['skorsten_over_nock_m']
tests/test_fasad_steg2.py:39,54,82,195,201   UI->backend skickar '1,0'
tests/test_fasad_forhandsvisning.py:64,84,98,101,112  fel vid '5,0'
tests/test_fasadritning_skorsten_tak.py:21,41,60,78   topp = nock + 1.0
```

Inget test refererar NVI eller avståndet skorsten↔nock.

Indata som finns för NVI-trädet: avstånd skorsten↔nock går att räkna ur `(sx, sy)` + takform + `bredd`/`langd`, men beräknas aldrig; taklutning, takform, `rokkanal_typ` (ny/befintlig) finns.

Saknas:
- A-punkten (sneddragning eldstad → genomföring i tak; vi antar skorstenen rakt upp från klickpunkten).
- Grannbyggnadens höjd för 10 m-linjen (ingen input).
- Skorstenens faktiska höjd för befintlig skorsten.
- Fall-logik (ett enda tal 0,3–3,0, inte minsta mynningshöjd per fall).

Räkning för 0160 LAHÄLL 12:9, 27° (indata från cache `startklart/output/eldstad_taby_lahall_12_9_ba164961/fasadritning_meta.json`, `vagg` bakåtlöst):

```
$ bash scripts/k.sh python3 -c "..."
langd=12.40 bredd=8.70 vagg=2.75 nock=4.92 taklut=27.0
Nuvarande skorsten_topp = nock + 1.0 = 5.92
NVI formel fall2: H = 2,3 * tan(27) = 1.172 m

[nara nock] sy=4.17 avst_nock=0.18 takbel=4.92
  Nuvarande: topp=5.92, hojd_over_takbel=1.00
  NVI fall=1: krav_mynning=5.92, krav hojd over takbel=1.00
  Diff (krav - nuvarande): +0.00 m

[mitt] sy=2.50 avst_nock=1.85 takbel=4.12
  Nuvarande: topp=5.92, hojd_over_takbel=1.80
  NVI fall=1: krav_mynning=5.32, krav hojd over takbel=1.20
  Diff (krav - nuvarande): -0.60 m

[nara takfot] sy=0.50 avst_nock=3.85 takbel=3.12
  Nuvarande: topp=5.92, hojd_over_takbel=2.80
  NVI fall=2: krav_mynning=4.30, krav hojd over takbel=1.17
  Diff (krav - nuvarande): -1.62 m
```

Dagens förval passar fall 1 (nära nock) men överdimensionerar både mitt (−0,60 m) och nära takfot (−1,62 m).

Byggsessioner A–D (med Tillåtna teständringar per session) står i `output/spec/405_kartlaggning_resultat.md`:
- A: `startklart/rules/nvi3000.py` + `tests/test_nvi3000.py` (ny) — ren regel, inga callers.
- B: `fasadritning.py` använder regeln som default när override saknas; existerande fixturer blir explicita.
- C: UI (`static/index.html`) visar beräknat värde + källa; fasadritningen skriver `'över nock ≥ 0,4 m'` vid fall 1.
- D: Lägg till A-punkten, grannhusets höjd och `skorsten_faktiska_hojd_m` för befintlig.

Status: OK.

## LC — Regelregister och avslut

Hårdkodade regelvärden i `startklart/` (grep `BBR|BFS|SS-EN|EN 1[36]|Boverket|PBL [0-9]`, 24 strängar i 7 filer):

```
startklart/generators/kontrollplan_eldstad.py:13,19,25,31,37,43,49,55,61,67,76,82,95,116,144
    13 BBR-strangar + kolumnrubriken 'Kontroll mot (BBR)' + 'Enligt PBL 10 kap. 6-8 paragraferna'
startklart/generators/kontrollplan.py:37          'Enligt PBL 10 kap. 6-8 paragraferna' (Komplementbyggnad)
startklart/generators/kontrollplan_rivning.py:124 'Enligt PBL 10 kap. 6-8 paragraferna'
startklart/actions/__init__.py:57                 'Anmalan kravs enligt PBL 6 kap 5 paragrafen vid installation/'
startklart/actions/resolver.py:108,118,129,142,153  5 PBL-hanvisningar (9 kap 2, 6 kap 5)
startklart/routes/attefall.py:156                 '(krav >= 4.5 m enligt PBL 9 kap 4a)'
startklart/routes/rivning.py:317                  samma text
startklart/rules/dop_val.py:13-15                 ('EN 16510', 3), ('EN 13229', 2), ('EN 13240', 1)
startklart/dop/katalog.py:153,156                 sektion = 'EN 16510' / 'EN 13240'
```

Förslag på regelregister (ej beslutat, bara text i resultatfilen):

```
data/regler/<id>.json  { id, text, kalla, dokument, foton, version, ikraft,
                         senast_kontrollerad, rader[] }
startklart/regler/regler.py:las('<id>')  hamtar dict ur JSON
tests/test_regelregister.py              failar om senast_kontrollerad > 183 dagar
Generator: skriver 'Kalla: Akersberga Vedspisars kontrollplan, verifierad 2026-11-05.'
           nederst i PDF:en i stallet for den gamla 'Enligt PBL 10 kap. 6-8 paragraferna'.
Manadsbevakning: cron (via vakt.py eller ny LaunchAgent) oppnar ny ko-session 1:a i manaden
                 som listar regler dar senast_kontrollerad < 60 dagar fran grans.
```

Resultatfil skriven:
```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/405_kartlaggning_resultat.md
```

STATUS.md session 405 överst, session 401 flyttad till `docs/status_arkiv.md` överst, `Senast uppdaterad: 2026-11-05 (session 405)`.

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/STATUS.md
   19698 /Users/max/StartKlart/STATUS.md
```

```
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q
.....                                                                    [100%]
5 passed in 0.11s
```

Commit + push:
```
$ bash scripts/k.sh git commit -m "docs: kartlaggning regler (session 405)"
[main c038659] docs: kartlaggning regler (session 405)
 2 files changed, 17 insertions(+), 9 deletions(-)

$ bash scripts/k.sh git push origin main
   26993fd..c038659  main -> main
```

Spegling + server:
```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 36 filer till /Users/max/StartKlart/output/docs

$ bash scripts/k.sh bash scripts/server.sh status
stoppad
```

Granskning:
```
$ bash scripts/k.sh python3 scripts/granska.py --session 405 --bas 26993fd46c25f7ef43b1e01569fdfa94073fb792
SKREV /Users/max/StartKlart/output/granskning/405.md
```

Fallna kommandon (ur `output/granskning/405.md`):
```
2026-11-05T14:36:55Z  exit=1  python3 -m pytest tests/test_docs_storlek.py -q
                              sista: 1 failed, 4 passed in 0.19s
                              (atgard: STATUS.md 405-avsnitt fortatades, testet gront pa nasta korning)
2026-11-05T14:38:45Z  exit=1  git add STATUS.md docs/status_arkiv.md output/spec/405_kartlaggning_resultat.md
                              sista: hint: ... "git config advice.addIgnoredFile false"
                              (atgard: output/ ar gitignored, filen togs bort ur add och tillhor spec-mappen)
```

VPS: ej kontrollerad. granska.

Status: OK.

## HEAD

```
$ bash scripts/k.sh git rev-parse HEAD
c038659ae3d7b93d893dab50652b0c626dc720a2
$ bash scripts/k.sh git rev-parse origin/main
c038659ae3d7b93d893dab50652b0c626dc720a2
```

HEAD lokalt = origin/main = `c038659ae3d7b93d893dab50652b0c626dc720a2`. VPS: ej kontrollerad.

## Förslag

- NVI 3000: Session A (ren regel i `startklart/rules/nvi3000.py` + `tests/test_nvi3000.py`) ger facit som regel innan generatorn ändras — risk: ingen; nytta: lathunden låses i test innan UI rör sig.
- Regelregister: lägg första JSON-filen `data/regler/kontrollplan_eldstad.v2.json` och hook som failar `tests/test_docs_storlek.py`-liknande om `senast_kontrollerad` > 183 dagar — nytta: en regelrotation per halvår utan manuell påminnelse; risk: DO-filen måste stämma med facit (behöver Maxs OK per rad).
- Kontrollplan-rader bevakas inte av test. En `tests/test_kontrollplan_eldstad_rader.py` som räknar rader + bevakar kolumnrubrikerna hindrar att ändringar sprids osynligt — nytta: regression upptäcks; risk: extra PDF-parsing ökar sviten.
