# Kort granskning session 528

## COMMITS
18c094a docs: uppdatera CLAUDE.md och STATUS.md
7407f34 528: exakt avstand till innervagg i planritningen

## FALLNA KOMMANDON
- 2026-11-14T08:17:12Z exit=127 python -m pytest tests/test_innervagg_matt_528.py -x -v
- 2026-11-14T08:17:15Z exit=1 python3 -m pytest tests/test_innervagg_matt_528.py -x -v

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_innervagg_matt_528.py (ny)
- Edit tests/test_innervagg_matt_528.py (ny)
  + ny: assert out is not None

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ADP — kartlaggning och andring
Status: OK
## ADQ — dokument
Status: OK
## ADR — avslut
Status: OK

## FORSLAG
- Harmonisera formatet mellan yttervaggspilar (ett decimal, `0,8 m`
via `pil_text_m`) och innervaggspilar (tva decimaler, `0,80 m` via
`pil_text_m_tva_dec`). Specen 528 kraver 2 decimaler for innervaggen
men yttervaggarna behaller gammalt format — det blir visuellt
inkonsekvent (se exempel_528 dar `0,80 m` och `0,8 m` ligger bredvid
varandra). Antingen hoja yttervaggen till 2 decimaler eller sanka
innervaggen till 1.
- Klientens canvas (static/js/eldstad.js) visar fortfarande `< 1 m`
for innervaggen oavsett placering — avstandet berraknas bara pa
servern. For att UI och PDF ska stamma vid trangre placeringar bor
motsvarande logik laggas i `_eldHittaInnervaggLinje` + `_eldPilarTva`
(med cacheversion `?v=` bumpad per test_cacheversion_519). Spec 528
tillater JS-andring endast om avstandet behover skickas; har racker
det att dubbla upp logiken pa klienten.
- Innervagg-flodet saknar helt satt att ange exakt position for den
verkliga innervaggen (bara `framfor/bakom/vanster/hoger`). Nar
eldstaden star mitt i ett stort rum placerar generatorn en
artificiell linje 1 m fran eldstaden (is_normal=True) och visar
`< 1 m` — kunden kan inte paverka det. Om Max vill ha verkligt matt
aven i storre rum behovs ett nytt falt `innervagg_avstand_m` eller
en kryssruta "rita vaggen som cirkel" i steg 3.
HEAD lokalt: 18c094a45423d0475078fd96c7a77d0862636d63
origin/main: 18c094a45423d0475078fd96c7a77d0862636d63
(VPS ej kontrollerad)
