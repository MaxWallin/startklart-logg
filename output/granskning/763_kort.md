# Kort granskning session 763

## COMMITS
33a4619 Ko 757: Fas C profiler + kundguide 0127 Botkyrka och 0138 Tyreso (ej valbara)

## FALLNA KOMMANDON
- 2026-12-03T11:24:32Z exit=2 grep -rn pilot\\\|PILOT /Users/max/StartKlart/startklart/config.py
- 2026-12-03T11:42:13Z exit=1 diff /Users/max/StartKlart/output/kartlaggning_756/guide_0127.txt /Users/max/StartKlart/output/kartlaggning_757/guide_01
- 2026-12-03T11:42:17Z exit=1 diff /Users/max/StartKlart/output/kartlaggning_756/guide_0138.txt /Users/max/StartKlart/output/kartlaggning_757/guide_01
- 2026-12-03T11:42:28Z exit=1 diff /Users/max/StartKlart/tests/fixtures/kommunprofil_baslinje_571.json /Users/max/StartKlart/tests/fixtures/kommunprof
- 2026-12-03T11:44:02Z exit=1 python3 -m pytest tests/test_kundguide_fasC_757.py -x --tb=short
- 2026-12-03T11:51:48Z exit=1 python3 -m pytest tests/ -k kundguide or profil or pilot --tb=line -q
- 2026-12-03T12:39:30Z exit=1 ps -p 29020 -o pid\,etime
- 2026-12-03T12:41:00Z exit=1 ps -p 37941 -o pid\,etime

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_kundguide_fasC_757.py (ny)
- Edit tests/test_pilotklart_fasB_746.py (HEAD)
  - gammal: assert not saknade, 'MATRIS saknar profilkommuner: %s' % saknade
  + ny: assert not saknade, 'MATRIS saknar pilotprofilkommuner: %s' % saknade

## BORTTAGNA ELLER SKIPPADE
- bash: bash scripts/k.sh mv /Users/max/StartKlart/tests/fixtures/kommunprofil_baslinje_571.json.new /Users/max/StartKlart/tests

## STATUS PER BETECKNING
## BNQ - profilerna
Status: OK
## BNR - kundguiden
Status: OK
## BNS - tester, commit
Status: OK

## FORSLAG
1. iphone_oinzoomat_mitt_ingen_overlap ar aterkommande rott (ingen av sessionens diff ror etiketter_overlapp-koden). Bor adresseras i egen session; antingen stabilisera (som 741 gjorde for ag2) eller acceptera skip-markering. Foreslas inget i denna session utan Max godkannande.
2. Specens krav 'pilotlistor far ej andras' uppfyllt - PILOTKOMMUNER i startklart/config/__init__.py bygger ur profiler.pilot, och 0127/0138 har pilot=false. static/js/kommuner.js oforandrad.
3. Spec sade 'Kodandring i kundguide.py bara om nagot inte gar med data'. Lagga till kommunkoder i _VIKT_UR_PRODUKTBLAD_KOMMUNER-setet ar en per-kommun-flagga som i princip kunde flyttas till profilen som 'vikt_ur_produktblad: true'; nuvarande losning ar minimal men datadriven profil-flagga vore renare; foreslas som refaktor i kommande session.
4. Tva andra kommuner i fas C (0126 Huddinge, 0125 Ekero) ar redan kartlagda med forslag i output/kartlaggning_756/. Enligt diff.md ar de valbara-kandidater utan ritmotor del b. Foreslas som nasta Fas C-sessioner (0125 behover Intygan-steg - (D)+(N) begransat, 0126 behover auto_beslut_val med Beslut Max fore).
5. 4 befintliga tester andrade med assert-notering - rekommenderar att framtida fas C-sessioner lagger profilkoder i en gemensam konstant for att undvika upprepade sparrar.
