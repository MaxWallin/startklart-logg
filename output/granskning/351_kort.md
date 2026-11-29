# Kort granskning session 351

## COMMITS
5c7e043 docs: kontroll av produktion (session 351)

## FALLNA KOMMANDON
- 2026-10-31T16:40:38Z exit=1 python3 output/e2e_prod_351/kor.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_351/0160
- 2026-10-31T16:42:13Z exit=1 python3 output/e2e_prod_351/kor.py --bas https://startklart.ai --kommun 0188 --ut output/e2e_prod_351/0188 --rokkanal be
- 2026-10-31T16:45:04Z exit=1 python3 output/e2e_prod_351/kor.py --bas https://startklart.ai --kommun 0115 --ut output/e2e_prod_351/0115 --rokkanal be
- 2026-10-31T16:46:21Z exit=1 python3 output/e2e_prod_351/kor.py --bas https://startklart.ai --kommun 0115 --ut output/e2e_prod_351/0115 --rokkanal be
- 2026-10-31T16:53:29Z exit=1 python3 output/e2e_prod_351/kor_bilder.py
- 2026-10-31T16:53:52Z exit=1 python3 output/e2e_prod_351/kor_bilder.py
- 2026-10-31T16:54:44Z exit=1 python3 output/e2e_prod_351/kor_bilder.py
- 2026-10-31T16:56:09Z exit=1 python3 output/e2e_prod_351/kor_bilder.py
- 2026-10-31T16:59:34Z exit=1 python3 output/e2e_prod_351/kor_bilder.py
- 2026-10-31T17:10:50Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## DS — forkontroll
## DT — kontroll i produktion
## DU — avslut

## FORSLAG
1. `output/e2e_prod_351/kor_bilder.py` lagger kundskripten att vanta pa `#eldp1` (wiz-panel) i stallet for `#eld-kommun` eller `state='visible'` pa en select som ar dold av label-stil. En gemensam helper (`scripts/pw_eldstad.py` eller `scripts/pw_rivning.py`) som exponerar `oppna_eldstad(page)` + `oppna_rivning(page)` och fastighetssok-steget skulle ratta flera skript (344, 347, 349, 351). Nytta: slipper fem olika timing-strategier. Risk: en till underhallspunkt — accepterbar om den aterbrukas direkt av e2e_prod.py.
2. Chrome `Page.goto` Timeout mot `https://startklart.ai/` falls tva ganger av fem skarpa korningar och tva ganger av fem bild-korningar (sju av tjugo). Lagga retry (ex. tre forsok med 30 s paus) i `scripts/e2e_prod.py` och `kor_bilder.py` sa kontrollen blir deterministisk. Nytta: en kommun kraver inte flera manuella retries. Risk: ingen.
3. `output/e2e_prod_351/kor.py` kan sattas defaults for fasadparametrarna (`takform=sadeltak`, `vagghojd=2,7`, `taklutning=27`, `skorsten-over-nock=1,0`) sa att forsta korningen inte faller med `STOPP: fasadsteget visas men inga fasadparametrar angivna`. Nytta: tar bort en atervandande fall-rad. Risk: ingen; e2e_prod.py:s egna flaggor overrider.
