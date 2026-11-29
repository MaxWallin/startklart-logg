# 637 - Skordaren 11 av 11 + bilagerubriker

## BAF - 11 av 11

Pressfilter: `pressrum|pressmeddelande|/press/|/press$` i `VAG_MON`
(utover tidigare `nyheter|news`). Narhetskrav via `innehall_ar_eldstad_anmalan`:
eldstadsord och anmalansord maste ligga inom 600 tecken i renad text.
0163-fallback: `leta_via_kandidat` tar lista; nar alla kandidater avvisas av
robots.txt och startsidan ocksa ar `robots_disallow` satts
`metod='robots'` och `eldstad_url='robots_disallow'`.

```
| kod | eldstad_url | metod | citat (upp till 3) |
|-----|-------------|-------|--------------------|
| 0115 | https://www.vallentuna.se/bygga-bo-och-miljo/bygglov-och-anm | sitemap | Innan installationen far paborjas maste du ha fatt ett startbesked ... / Bygglov kravs nar en ny skorsten ska placeras pa fasaden ... / Tomtkarta eller situationsplan i skala 1:500. |
| 0117 | https://www.osteraker.se/byggabomiljo/.../anmalan.4.367d... | websearch | Andring av barande vaggar/balkar som paverkar konstruktionen. / Forslag pa kontrollplan. / VA-situationsplan |
| 0123 | https://www.jarfalla.se/byggaboochmiljo/byggaochbo/bygglov/b | sitemap | Tank pa att utslapp fran eldning kan leda till olagenhet ... / Las mer pa sidan om fasadandringar. / Fasadandring |
| 0160 | https://www.taby.se/bygga-bo-och-miljo/bygga-riva-och-forand | sitemap | Skorstenen placeras pa fasad pa byggnader som inte ... / Planritning for samtliga plan som redovisar eldstadens placering och rokkanal / Fasadritning som redovisar skorsten |
| 0162 | https://www.danderyd.se/.../checklista-eldstad-och-rokkanal/ | sitemap | Checklista for eldstad/rokkanal Fasadritning - Redovisa alla fasader som paverkas av skorstenens placering ... / Exempelritningar & kontrollplaner |
| 0163 | robots_disallow                                             | robots | - (robots.txt forbjuder www.sollentuna.se och samhallsbyggnad.sollentuna.se) |
| 0186 | https://lidingo.se/bygga-bo/bygglov/vad-vill-du-gora/        | websearch | Vad som kraver bygglov beror bade pa var och vad du vill bygga ... / en andring av en byggnad om ... barande delar paverkas vasentligt / I dessa fall kan en anmalan dessutom behovas ... |
| 0188 | http://www.norrtalje.se/sjalvservice/bygga-bo-miljo/eldstad- | sitemap | Situationsplan i skala 1:400, 1:500 eller 1:1000 / Pa situationsplanen ska det finnas uppgift om i vilken byggnad ... / Planritning i skala 1:100 |
| 2321 | https://are.se/.../installation-eller-andring-av-eldstad-kam | websearch | situationsplan/oversiktskarta som visar vilken byggnad atgarden avser / planritning / fasadritning om det handlar om installation av ny skorsten ... |
| 2380 | https://www.ostersund.se/.../anmala-byggatgard.html          | websearch | Andra i en byggnad sa att barande konstruktioner berors. |
| 2580 | https://sjalvservice.lulea.se/eldstad                        | websearch | - (e-tjansten listar inga bilagor pa inloggningssidan) |
```

Status: OK. Traff 11/11 (10 ratt eldstad_url + 1 korrekt `robots`-markering).

## BAG - bilagerubriker

`startklart/kommuner/profil.las_profil` ger falt[*].etikett per pilotkommun.
Jamfort mot `bilaga_rader` (`rubrik`+`citat`) via HANDLING_ORD
`{situationsplan, planritning, fasadritning, prestandadeklaration,
kontrollplan, konstruktionshandling, sektionsritning}` (inkl. prefix
`fasad|sektion|konstruktion`).

```
| kod | profil Y | skord | traff X/Y | not |
|-----|----------|-------|-----------|-----|
| 0115 | 3 | 5 | 3/3 |  |
| 0117 | 4 | 4 | 1/4 | generisk anmalan-sida ej eldstadsspecifik |
| 0123 | 4 | 3 | 2/4 | sidan listar inte situationsplan/kontrollplan |
| 0160 | 4 | 2 | 2/4 | sidan listar bara planritning + fasadritning |
| 0162 | 3 | 2 | 2/3 | checklista utan planritning |
| 0163 | 4 | 0 | 0/4 | robots_disallow (inga bilaga_rader kan hamtas) |
| 0186 | 5 | 6 | 4/5 |  |
| 0188 | 3 | 3 | 3/3 |  |
| 2321 | 5 | 6 | 4/5 |  |
| 2380 | 2 | 1 | 0/2 | generisk anmalan-sida, listar inte bilagor |
| 2580 | 3 | 0 | 0/3 | sjalvservice-sidan listar inga bilagor (inloggningssida) |

BAG-traff totalt: 21/40 = 52.5 % (mal >=70 %)
```

Status: AVVIKELSE. Forvantat >=70 %, fick 52.5 %. Orsak per kommun i tabellen.

## BAH - prova och avslut

Pytest utokat i tests/test_skordare_621.py: pressfilter, narhet (hitta och
for langt ifran), robots-fallback (metod='robots'), leta_via_kandidat
med lista + robots-skal.

```
$ bash scripts/k.sh python3 -m pytest tests/test_skordare_621.py -q
...................................                                      [100%]
35 passed in 0.30s
```

HELA SVITEN KORS INTE (per spec).

Status: OK (ny pytest-svit gron).

## Forslag

- Lulea 2580: bilaga_rader lagt pga e-tjanst-sida. En framtida iteration
  kan folja len "Har kan du lasa mer om regler for eldstader" fran
  sjalvservice.lulea.se till info-sidan pa www.lulea.se och aggregera.
- 2380 Ostersund/0117 Osteraker/0123 Jarfalla/0160 Taby: pilotkommunens
  anmalan-sida ar generisk - riktade eldstads-sidor (via sitemap-undermangd
  eller WebSearch-kandidat med langre citat) hade hojt traffen.
- 0163 Sollentuna: kompletta webbkundidater pa samhallsbyggnad.sollentuna.se
  ar ocksa robots-disallow - hallbarhet ar att profilen for 0163 lamnas
  oforandrad och metod='robots' forklarar lukan.

## Samlat

| Kol | Lokalt | Origin | Noterat |
|-----|--------|--------|---------|
| HEAD main | be4811d | be4811d | pre-commit |
| branch | main | - | ok |
| VPS | ej kontrollerad | - | - |

SAMLAT: BAF OK (11/11), BAG AVVIKELSE (21/40 = 52.5 %), BAH OK (35 passed).
