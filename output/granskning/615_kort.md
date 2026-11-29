# Kort granskning session 615

## COMMITS
6111455 Kommunprofil Åre 2321 (615)

## FALLNA KOMMANDON
- 2026-11-23T13:39:54Z exit=1 ls /Users/max/StartKlart/startklart/data/fi_2321
- 2026-11-23T13:51:07Z exit=1 python3 -m pytest /Users/max/StartKlart/tests/test_kommunprofil_571.py -x
- 2026-11-23T13:54:59Z exit=1 python3 -m pytest /Users/max/StartKlart/tests/test_kommunprofil_571.py /Users/max/StartKlart/tests/test_pilotkommuner_18

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_kommunprofil_571.py (HEAD)
  - gammal: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '238
  + ny: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '232
- Edit tests/test_kommunprofil_571.py (HEAD)
  - gammal: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '238
  + ny: assert set(profiler.keys()) == vantade
- Write tests/test_kommunprofil_2321_615.py (ny)

## BORTTAGNA ELLER SKIPPADE
- tests/test_kommunprofil_2321_615.py: pytest.skip('scripts.pilotklart ej tillganglig: %s' % e)
- tests/test_kommunprofil_2321_615.py: pytest.skip('ARL STOPP eller api-fel: HTTP %d: %s'

## STATUS PER BETECKNING
## AUP — Fore
Status: OK
## AUQ — Profil och data
Status: OK
## AUR — Tester
Status: OK
## AUS — Bilder och avslut
Status: OK

## FORSLAG
- `static/index.html` kom med i commiten med ocksa pre-existing andringar
utanfor 615-scopet (css/main.css ?v-bump, 'Visa detaljer för branschstandard'
-> 'Visa detaljer om skorstenens höjd', alt-text pa NVI 3000-SVG -> BFS 2024:7).
Dessa var redan i arbetstraet nar sessionen borjade (M static/index.html i
initialt git status). Min enda egna andring var kommuner.js-versionen pa rad
1414. Rekommendation: bedom om Max vill splitta commiten eller lamna ihop.
- fasadritning_niva for 2321 returnerar 'valfri' aven for 'befintlig' (samma
monster som 2580), eftersom nuvarande regelmotor laser byggr.bilagor.falt
lage forst. Kravsidan sager 'fasadritning om det handlar om installation av
ny skorsten'. For att stodja strikt None vid befintlig krav byggr-saknar
eller en profilflagga 'fasad_rokkanal_kravs_lista' som overrider byggr-falt
— hallbart beslut for framtida ryddning.
- byggr/2321.json har `steg={}` och `_ej_verifierat=true`. Nasta gang e-tjansten
gas igenom med BankID kan fulla_steg for 2321 fa riktig stegtext.
- Topografi50 for kn2321 ar 403 (Forbidden) fran dl1.lantmateriet.se.
Icke-blockerande i dagens flode men bor kartlaggas infor eventuell
rivnings-/kompletterande anvandning i Åre.
- Testfastigheten MÖRVIKEN 2:37 ligger i publika prospekt — Max bor bekrafta
innan fortsatt bruk.
---
HEAD main:    6111455e94760671972893f569de360aad76364f  Kommunprofil Åre 2321 (615)
origin/main:  6111455e94760671972893f569de360aad76364f  Kommunprofil Åre 2321 (615)
VPS ej kontrollerad (ingen deploy).
SAMLAT: OK
