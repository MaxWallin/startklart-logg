# Kort granskning session 253

## COMMITS
bb52d5f docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-23T11:56:45Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_253/0160 --rokkanal befintlig
- 2026-10-23T11:57:41Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_253/0160 --rokkanal befintlig
- 2026-10-23T11:59:02Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_253/0160 --rokkanal befintlig
- 2026-10-23T12:00:08Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0188 --ut output/e2e_prod_253/0188 --rokkanal befintlig
- 2026-10-23T12:02:32Z exit=1 python3 output/e2e_prod_253/extra/startsida.py
- 2026-10-23T12:03:26Z exit=1 python3 output/e2e_prod_253/extra/startsida.py
- 2026-10-23T12:15:41Z exit=1 python3 scripts/kontrollera_integritet.py

## SVITEN
- 2026-10-23T11:54:46Z  2602 passed, 1 skipped, 59 warnings in 1957.15s (0:32:37)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## PV — förkontroll
## PW — deploy
## PX — kontroll i fem kommuner (AVVIKELSE)
AVVIKELSE: scripts/e2e_prod.py faller för alla kommuner. Playwright/Chrome på min lokala maskin kan inte prata ut (ERR_TIMED_OUT) trots att curl mot samma värdar lyckas (HTTP 200). Det är en lokal miljöfråga, inte servern. Produktionen svarar normalt på direkta anrop.
## PY — montörsflödet stängt
## PZ — dokumenten
## QA — avslut

## FORSLAG
1. Rota ur varför Chrome/Playwright inte kan prata ut från min lokala maskin trots att curl funkar — kan vara MacOS brandvägg eller nätverksfilter. Blockerar hela PX i nattkörningar och förhindrar verifiering av UI-flöden mot produktion. Risk: deploys passerar utan skarp UI-rök. Nytta: återställer skarp verifiering av Playwright-flöden.
2. Byt wait_until='load' → wait_until='domcontentloaded' i scripts/e2e_prod.py:540 (en rad). Risk: minimal — övriga Playwright-skript i repot gör redan så (jfr `scripts/skarmbilder_rivning_250.py:39`). Nytta: e2e_prod blir robustare mot långsamma kart-/tile-resurser och mot nätverksprofiler där load-event dröjer.
3. Rätta rokror_diameter_mm-flaggan `endast_ytterdiameter` för de 48 produkter som fastnar i `kontrollera_integritet.py` (bland annat Contura i40, Connect 596/556/510, i400). Ligger kvar sessioner igenom. Nytta: 0 FEL i integritetskontrollen; mindre brus i rapporterna. Risk: ingen — enbart data i produktregistret.
