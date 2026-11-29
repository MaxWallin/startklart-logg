# Kort granskning session 639b

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-26T07:38:32Z exit=1 lsof -ti:8000 -sTCP:LISTEN

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BAR — forkontroll
## BAS — deploy
EJ KORD (STOPP i BAR; inga ytterligare SSH-anrop mot servern utover den icke-skrivande HEAD-lasning som V kravs fran).
## BAT — kontroll efter deploy
EJ KORD (STOPP i BAR).
## BAU — dokumenten
EJ KORD (STOPP i BAR; ingen deploy att dokumentera).
## BAV — avslut

## FORSLAG
- Lagg till en forhandscheck i specfiler som laser git log aadd9ec..HEAD och bekraftar att alla commits matchar specens motsner (t.ex. '638'/'docs:'), sa att ett sent 637-stopp fangas forre sessionen startar. Nytta: STOPP syns i promptgenereringen. Risk: ingen kand.
- Alternativt: tillat 'Skordare'-prefix for commits om Max vill att skordar-sessioner ska rida med pa ordinarie deploys. Nytta: farre stopp. Risk: spec blir mindre strikt.
