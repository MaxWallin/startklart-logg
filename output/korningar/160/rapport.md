# AVSLUTSRAPPORT Session 160

## BH — baslinje och dagens fastighetssok

Nyckelord: BASLINJE.

```
9636214797e1cdf5ce7ace722a4cef7378edab9d
9636214797e1cdf5ce7ace722a4cef7378edab9d
```

```
BASLINJE OK
```

Spec `/Users/max/StartKlart/output/spec/160_utredning_sok_adress.md` ar 2605 bytes:

```
    2605 /Users/max/StartKlart/output/spec/160_utredning_sok_adress.md
```

Dagens steg 1 i eldstadsflodet:
- fyra falt (`Kommun`, `Trakt`, `Block`, `Enhet`): `static/index.html:381-399`.
- `eldSearch()`: `static/js/eldstad.js:199-247`; `POST /fastighet/search` med `{kommun_kod, trakt, block, enhet}`: `static/js/eldstad.js:206-214`.
- route: `startklart/routes/fastighet.py:40-110`; `lm.download_fastighetsindelning` (`startklart/api/lantmateriet.py:114`) + `lm.find_fastighet_by_beteckning` (`startklart/api/lantmateriet.py:123-148`).
- lantmaterikalla: `Fastighetsindelning Nedladdning, vektor` (dl1-GeoPackage). `docs/ref/lantmateriet.md:30-33, 44-59`.
- auth: `TokenManager` i `startklart/api/__init__.py:19-50` med `LM_CLIENT_ID`/`LM_CLIENT_SECRET` (`startklart/config.py:6-7`) och scope `device_<sha256(host:pid)[:12]>` mot `apimanager.lantmateriet.se/oauth2/token`.

Status: OK.

## BI — Lantmateriets tjanster for Belagenhetsadress

Nyckelord: Belägenhetsadress.

Fulltext av avgiftsdokumentets kapitel om Belägenhetsadress Direkt + Referens Uppslag Adress + Registerbeteckning Direkt (sidor 26-30), hamtad ur `https://www.lantmateriet.se/globalassets/geodata/geodataprodukter/avgifter_och_leveransinformation_for_geodata.pdf` v2.31 (2026-05-29):

```
BELÄGENHETSADRESS DIREKT
Hämta adress
Med adressens identifierare (id) 0 kr
Med registerenhet (id) 0 kr
Med koordinat (punkt) 0 kr
```

```
REGISTERBETECKNING DIREKT
Hämta registerbeteckning
Med koordinat (Punkt)  0 kr
Med kriteriefiltrering  0 kr
Med registerenhet (fastighetsnyckel) 0 kr
REFERENS UPPSLAG ADRESS
Hitta belägenhetsadress
Filtrering med kommun, adressområde och adressplats 0 kr
```

Belagenhetsadress Nedladdning, vektor (sida 17):

```
Belägenhetsadress Nedladdning, vektor
Innehåll: Produkten innehåller belägenhetsadresser.
Licensavgift: 0 kr
Geografiskt utsnitt: Kommun
Koordinatsystem: SWEREF 99 TM (EPSG:3006)
Leveransformat: GeoPackage
Leveransmedium: Via STAC-API för nedladdning.
Övrigt:   Omfattas av juridisk prövning i enlighet med fas-
tighetsregisterlagen och dataskyddsförordningen.
Särskilda användningsvillkor måste godkännas.
```

Tabell (tjanst | avtal | kostnad | villkor | kalla) star i `docs/ref/sok_adress_utredning.md` under BI. Nycklarna i koden (`LM_CLIENT_ID`/`LM_CLIENT_SECRET`) ar samma oavsett produkt, men scope-namn och ändamalsprövning for Belagenhetsadress Direkt, Referens Uppslag Adress och Registerbeteckning Direkt ar okanda i repo (okand status). `docs/ref/lantmateriet.md:40` listar dem som FRL-skyddade och "kräver organisationsprenumeration".

Status: OK.

## BJ — forslag till flode

Nyckelord: Adress.

Steg 1 far tva val:

1. `Fastighetsbeteckning` (oforandrat).
2. `Adress`: `Kommun` + fritextinput `Adress` med autocomplete (minst 3 tecken, debounce 300 ms).

Backend: ny route `/api/fastighet/sok_adress` som kedjar `Referens Uppslag Adress` -> `Belagenhetsadress Direkt` -> `Registerbeteckning Direkt`, aggregerar och fortsatter sedan som i dag i `startklart/routes/fastighet.py:40-105` med lokalt GeoPackage for geometri och byggnader.

Varianter efter sok:
- Exakt en fastighet: samma vy som idag.
- Flera fastigheter pa samma Adress: radiolista med `BETECKNING - adress - area`, anvandaren valjer.
- Ingen traff: fel + knapp "Byt till Fastighetsbeteckning".

Pafverkan:
- Playwright-tester som fyller `#eld-trakt`/`#eld-block`/`#eld-enhet` (`tests/test_frontend_eldstad_behavior.py:562`, `tests/test_frontend_klick.py`, `tests/test_fasad_forhandsvisning.py`, `tests/test_e2e_prod_kommun.py`) overlever om Fastighetsbeteckning-fliken ar default for KUNDFLODE=0.
- KUNDFLODE=1: Adress-fliken ar default.
- KUNDFLODE=0 (montorsflodet): montoren valjer sjalv.
- `config/testfastigheter.csv` behover adress for 0160, 0188, 0117, 0115 (bara 0162 har adress idag).

Juridisk forutsattning: Max maste ha ändamalsprövning + licensavtal hos Lantmateriet innan skarpa anrop. Alternativ: `Belagenhetsadress Nedladdning, vektor` (per kommun, GeoPackage) kraver ocksa prövning men ger offline-sok.

Storlek + uppdelning (max 6 beteckningar per session):

- Session N (M): backend `/api/fastighet/sok_adress` + `/api/fastighet/forslag_adress`, test-fixtures, prov mot `api-ver.lantmateriet.se`.
- Session N+1 (M): frontend "Adress"-flik + autocomplete + lista med flera fastigheter + Playwright-tester for de tre fallen.
- Session N+2 (S): KUNDFLODE=1 default-flik + `scripts/e2e_prod.py --adress` + `config/testfastigheter.csv`-uppdatering.

Totalt ~12-15 beteckningar. Ingen kod andrad i session 160.

Status: OK (forslag).

## BK — dokument och avslut

Nyckelord: granska.

Dokument:

```
   29992 /Users/max/StartKlart/CLAUDE.md
   17186 /Users/max/StartKlart/STATUS.md
   47178 total
```

Dok-storlek-tester:

```
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED      [ 20%]
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED      [ 40%]
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED         [ 60%]
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED [ 80%]
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED [100%]
```

Commits + push:

```
[main 0a0914e] docs(session160): utredning sok pa adress
 1 file changed, 99 insertions(+)
 create mode 100644 docs/ref/sok_adress_utredning.md
```

```
[main 6d03325] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 25 insertions(+), 13 deletions(-)
```

```
   9636214..6d03325  main -> main
```

Spegling + server-status + granska:

```
Speglat 29 filer till /Users/max/StartKlart/output/docs
```

```
stoppad
```

```
SKREV /Users/max/StartKlart/output/granskning/160.md
```

Fallna kommandon (ur `output/granskning/160.md`):

- 2026-10-16T06:49:03Z `python3 scripts/baslinje.py` exit=2 (saknade `--head`, forsta forsoket; kord ratt efterat).
- 2026-10-16T06:50:10Z `git log --oneline --all` exit=141 (SIGPIPE fran `| head -5`, utdata producerad som normalt).
- 2026-10-16T06:50:57Z `curl -s ... geotorget.lantmateriet.se/geodataprodukter/belagenhetsadress-direkt-api` exit=60 (SSL cert-verify i macOS Keychain; omkordes med `-k`).
- 2026-10-16T06:51:01Z `curl -sL -w HTTP code ... -A Mozilla/5.0 geotorget.lantmateriet.se/geodataprodukter/belagenhetsadress-direkt-api -o /tmp/belagenhet.html` exit=60 (samma SSL-fel; omkordes med `-k` som gav HTTP 200).
- 2026-10-16T06:53:19Z `python3 -c pdftotext ...` exit=1 (pdftotext ej installerat; bytt till `pypdf.PdfReader` som fungerade).

Status: OK.

## Forslag

- Lagg `--adress` som Hitta-grund i `scripts/e2e_prod.py` sa fort juridisk prövning klarnar. Prio efter kommande implementation.
- Infor `config/testfastigheter.csv` med adress for 0160, 0188, 0117, 0115 nar Max har valt verkliga adresser. Behovs for Adress-flikens Playwright-tester.
- Overvag att forhandsgranska `Belagenhetsadress Nedladdning` som fallback: samma mönster som dagens fastighetsindelning, offline-sok, mindre juridisk komplexitet an direktanrop.

HEAD lokalt: `6d0332577a1656ddeb468f3a4854134f09069b2f`
origin/main: `6d0332577a1656ddeb468f3a4854134f09069b2f`
VPS: `7a7ab9f` (CLAUDE.md "Produktion kor commit"-raden, deploy session 158). Ingen deploy i session 160.
