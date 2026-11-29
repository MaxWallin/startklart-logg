# Kort granskning session 324

## COMMITS
75f1efa fix(session324): gamla vaggrutan dold i kundflodet

## FALLNA KOMMANDON
- 2026-10-30T06:48:50Z exit=127 rg -n _eldUppdateraNaraVagg\|eld-nara-vagg static/js/eldstad.js static/index.html
- 2026-10-30T06:58:00Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_steg3_nara_yttervagg.py (HEAD)
  - gammal: assert v['hidden'] is False, v
  - gammal: assert '0 cm' in v['text'], v
  + ny: assert v['hidden'] is True, v
- Edit tests/test_planritning_rum_ui_316.py (HEAD)
  - gammal: assert '0 cm' in txt
  + ny: assert hidden is True
- Write tests/test_dolj_vaggruta_324.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AQ — andring
## AR — avslut

## FORSLAG
1. `scripts/k.sh` kan fallback till `grep -rn` nar `rg` saknas, s\u00e5 kartlaggning via wrapper slipper fallna kommandon pa maskiner utan ripgrep. Nytta: tystare granskningslogg. Risk: grep ar langsammare pa storre repo.
2. Fallna lsof-anrop i avslutsscriptet (`lsof -i :8000 || echo PORT_8000_FRI`) ger alltid en fallet-rad; byt till `ss`/`netstat`-koll eller formulera om till en kommando som exit 0. Nytta: ingen falsk fallet-rad i granska.py. Risk: en annan verifiering som ocks\u00e5 kraver underhall.
3. Dead-code-check: `_eldUppdateraNaraVagg` i `static/js/eldstad.js` ar nu i praktiken en no-op (bada grenar hider boxen). Overvag en stadning till en tomfunktion med en kort kommentar om varfor varningslogiken ersatts av A/B/C-panelen fran 319. Nytta: enklare kod. Risk: dolde text/avstandsformat anvandes av n\u00e5got spar som gronna tester inte fangar.
