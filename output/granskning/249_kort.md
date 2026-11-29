# Kort granskning session 249

## COMMITS
53e1799 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-22T09:20:42Z exit=2 bash scripts/baslinje.py --head 18d91b2
- 2026-10-22T10:00:10Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_249/0160 --rokkanal befintlig
- 2026-10-22T10:01:16Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_249/0160 --rokkanal befintlig
- 2026-10-22T10:12:09Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0188 --ut output/e2e_prod_249/0188 --rokkanal befintlig
- 2026-10-22T10:13:52Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0188 --ut output/e2e_prod_249/0188 --rokkanal befintlig
- 2026-10-22T10:21:07Z exit=1 python3 output/korningar/249/kor_rivning_extra.py
- 2026-10-22T10:21:56Z exit=1 python3 output/korningar/249/kor_rivning_extra.py
- 2026-10-22T10:24:04Z exit=1 bash -c pdftoppm -r 110 -png output/e2e_prod_249/extra/Guide_rivning_0117.pdf output/e2e_prod_249/extra/guide_0117 -f 1 
- 2026-10-22T10:29:49Z exit=1 python3 scripts/kontrollera_integritet.py
- 2026-10-22T10:37:47Z exit=1 bash -c lsof -ti:8000 \| wc -l\; lsof -ti:8000

## SVITEN
- 2026-10-22T09:56:17Z  2587 passed, 1 skipped, 59 warnings in 1923.55s (0:32:03)
- 2026-10-22T09:56:21Z  2587 passed, 1 skipped, 59 warnings in 1923.55s (0:32:03)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
- bash: bash scripts/k.sh bash -c "rm -f /tmp/svit_249.log /tmp/svit_249.pid; nohup python3 -m pytest tests/ -q > /tmp/svit_249.

## STATUS PER BETECKNING
## PG — forkontroll
## PH — deploy
## PI — kontroll i fem kommuner
## PJ — montorsflodet stangt
## PK — dokumenten
## PL — avslut
AVVIKELSE: 48 rader-flaggan ar en kand rest fran produktregistret (inte en regression fran deploy 249). Spec: `Upptackta fel redovisas, de rattas inte.`

## FORSLAG
1. e2e_prod.py byter `page.goto(args.bas)` till `page.goto(args.bas, wait_until='domcontentloaded')` enligt CLAUDE.md:s Playwright-regel — tre av fem korningar i PI foll vid forsta forsoket pa `wait_until='load'` innan omkorning gick igenom. Nytta: faerre instabila PI-korningar vid skarp deploy. Risk: minimal; redan sedan tidigare framre regel i CLAUDE.md.
2. Lagg till en liten helper `scripts/download_prod.py` eller miljovariabel-sattning for CA-bundle sa `urllib.request` fungerar mot `https://startklart.ai`. PI gjorde om DNS-/certifikat-detour via `curl` och `requests` — ett CA-fix tar bort behovet av det omsteget. Risk: ingen; andrar inget i produktion.
3. Rivningens Playwright-driv saknar en standardiserad `scripts/e2e_rivning_prod.py` motsvarighet till `e2e_prod.py`. I session 249 skrevs `output/korningar/249/kor_rivning_extra.py` ad hoc. En stabil variant i `scripts/` sparar tid vid framtida deploy-kontroller av rivningsflodet. Nytta: mindre risk att missa fel i rivningens frontend/backend-koppling. Risk: ett nytt skript att underhalla; sma for en pilot med tva firmor.
