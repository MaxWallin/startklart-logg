# Kort granskning session 641

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-26T09:07:01Z exit=2 grep -n LM_CLIENT_ID\\\|RuntimeError /tmp/sk641_aadd9ec/startklart/utils/beteckning.py /tmp/sk641_aadd9ec/startklart/con
- 2026-11-26T09:07:46Z exit=1 python3 /Users/max/StartKlart/output/kartlaggning_641/gen641.py /tmp/sk641_7ed4ec6 /Users/max/StartKlart/output/kartlagg
- 2026-11-26T09:10:29Z exit=128 git -C /Users/max/StartKlart log --oneline 562c..HEAD -- startklart/generators/fasadritning.py
- 2026-11-26T09:14:38Z exit=1 lsof -iTCP:8041 -sTCP:LISTEN

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BAZ — aterskapa och hitta forsta commit. Status: OK
## BBA — orsak och forslag. Status: AVVIKELSE
## BBB — avslut. Status: OK

## FORSLAG
- Aktivera cache-brytande ETag eller `?v=<commit-sha>` pa png-base64-svar fran `/api/eldstad/fasad_forhandsvisning` om hypotes (1) stammer — eliminerar `befintlig`-default-tystnaden.
- Overvag att andra `eldstad.js:3104-3105` sa att saknad radio ger 400 fran backend i stallet for tyst fallback till `befintlig` — en explicit valdefault ("invandig") pa serverns sida gor felet omojligt.
- `_rita_invandig_rokkanal` tar ingen hansyn till `y_bot + 0.1 > y_top` — i det fallet ritas bara Eldstad-rutan, ingen stickchad linje. Lagg till en kort stickchad linje uppat (t.ex. 0,2 m) sa Eldstad-rutan alltid har en visuell "koppling" uppat, aven i degenererade fall. Inte en bugg, men gor felsokning lattare.
