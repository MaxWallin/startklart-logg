# Kort granskning session 743

## COMMITS
3d31e8a Ko 743: Fas B profiler + kundguide 0183/0139/0187 (Sokigo Medborgarservice)

## FALLNA KOMMANDON
- 2026-12-02T11:08:22Z exit=1 ls /Users/max/StartKlart/data/byggr/
- 2026-12-02T11:09:54Z exit=2 grep -n KOMMUNNAMN\\\|0184\\\|0380 /Users/max/StartKlart/startklart/config.py
- 2026-12-02T11:17:36Z exit=127 python -c $'\nfrom startklart.kommuner.profil import rensa_cache, las_profil, alla_profiler\nrensa_cache()\nfor kod in (
- 2026-12-02T11:21:39Z exit=1 diff /Users/max/StartKlart/output/kartlaggning_737/guide_0183.txt /Users/max/StartKlart/output/kartlaggning_743/guide_01
- 2026-12-02T11:57:59Z exit=1 diff /Users/max/StartKlart/output/kartlaggning_737/guide_0139.txt /Users/max/StartKlart/output/kartlaggning_743/guide_01
- 2026-12-02T11:57:59Z exit=1 diff /Users/max/StartKlart/output/kartlaggning_737/guide_0187.txt /Users/max/StartKlart/output/kartlaggning_743/guide_01

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_kundguide_fasB_743.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BLW - profilerna (nyckelord: etjanst_svar)
Status: OK
## BLX - kundguiden (nyckelord: kundguide)
Status: OK
## BLY - tester, commit (nyckelord: SAMLAT)
Status: OK

## FORSLAG
- Ingen regelexpert-granskningsfil finns for 743 (`output/granskning_regel/743.md` saknas). CLAUDE.md regel 433 kraver granskning av spec om regler/kundtext/handlingar innan kon. Sakerhetssparren foll inte och koren klarade sig, men framtida sessioner som rorer kundtexter i profiler bor granskas av regelexperten forst for att pricka ev. hittepa-formuleringar i e-tjansternas faltnamn.
- Guidens Fyll i-tabell for sokigo_medborgarservice fungerar via `anmalan_avser`, `kontrollansvarig_fraga` och `under_enbostadshus` som Sokigo ByggR-profilerna inte har. Om fas B steg 4 (0191 Sigtuna Open ePlatform) ska aterbruka `anmalan_avser` kommer rendermonstret behova en liten utokning: kryssrutor i stallet for 'Installation -> kryssa X + Y', och eventuellt eldstad_eller_rokkanal-fragan som ersatter underval. Enklast att speca det explicit infor fas B steg 4.
- `profil_kommuner()` i `scripts/pilotklart.py` kommer nu ocksa inkludera 0183/0139/0187 (precis som 742 noterade for 0184/0380). Om `scripts/pilotklart.py --alla` sedan kors mot dessa misslyckas scriptet eftersom koderna inte finns i MATRIS. Overvag att filtrera `profil_kommuner()` pa `pilot=True` eller lagga till dummy-poster. Spar till fas B ar klar.
- `_bygg_fyll_i_717` sokigo_medborgarservice-grenen fylls med 'Fyll i' om kundens `etjanst_falt`-input saknar varde. I kundflodet finns det inga eldstadsfalt att fylla fran, men byggnadstyp kunde kommas fran vilken byggnadstyp kunden valde pa webbplatsen. Spar till en session som tittar pa att forifylla profilens byggnadstyp-rad.
