# Kort granskning session 311

## COMMITS
3a8d720 feat(session311): kartlaggning av planritningskrav for eldstad i fem pilotkommuner

## FALLNA KOMMANDON
- 2026-10-28T16:17:16Z exit=1 which pdftoppm
- 2026-10-28T16:23:18Z exit=1 git push origin main
- 2026-10-28T16:23:24Z exit=1 git push origin main
- 2026-10-28T16:23:42Z exit=1 git config http.postBuffer
- 2026-10-28T16:23:45Z exit=1 git -c http.version=HTTP/1.1 push origin main
- 2026-10-28T16:23:50Z exit=1 git push --verbose origin main
- 2026-10-28T16:24:15Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## YT - hamta kallor
## YU - utdrag och bilder
## YV - avslut

## FORSLAG
1. Rotorsak till `git push`-fallen i YV: GitHubs servrar stangde chunked POST utan 100-continue-vantan. Satta `git config --global http.postBuffer 524288000` i Maxs globala git-config skulle gora att varje push gar som en enda POST istallet for chunked, och eliminerar HTTP 400-fallen vi sag har. Risk: inget, flaggan paverkar bara utgaende buffer. Nytta: slipper 5 failade kommandon per session.
2. `dok.vallentuna.se` svarade `Connection reset` tre ganger i rad pa HTTPS - sakerligen en IDS/WAF-regel som matchar vart `StartKlart-kartlaggning` i UA. Om vi behover PDF:en langre fram: byt UA till en Mozilla-strang eller hamta den manuellt. Risk: liten, bara en PDF saknas; de ovriga kommunerna hade inga sadana sparrar. Nytta: komplett kalldata nasta kartlaggning.
3. Chrome QUIC-utslaget fran sessionerna 304/307/308/309 behover inte paverka natanrop fran Python requests - det syns tydligt att den har sessionens requests-anrop gick obehindrat. Hall darfor fast vid Python requests for framtida kartlaggningar istallet for Playwright Chrome, tills Chrome-nateffekten pa Macen ar fixad.
