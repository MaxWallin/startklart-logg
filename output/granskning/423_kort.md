# Kort granskning session 423

## COMMITS
2fc5423 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-06T10:49:19Z exit=1 python3 output/e2e_prod_423/e2e_423.py
- 2026-11-06T10:53:57Z exit=2 python3 scripts/e2e_prod.py --session 423 --rokkanal befintlig
- 2026-11-06T10:57:37Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0188 --ut output/e2e_prod_423/0188 --rokkanal befintlig
- 2026-11-06T10:58:24Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0188 --ut output/e2e_prod_423/0188 --rokkanal befintlig
- 2026-11-06T10:59:11Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0188 --ut output/e2e_prod_423/0188 --rokkanal befintlig

## SVITEN
- 2026-11-06T10:44:37Z  9 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## NT — förkontroll (Status: OK, nyckelord: passed)
## NU — deploy (Status: OK, nyckelord: migrations)
Status: OK.
## NV — kontroll efter deploy (Status: OK med en AVVIKELSE, nyckelord: e2e_prod_423)
Status: OK (AVVIKELSE: planritning bbox 124 mm hittades inte; alla övriga kontroller OK).
## NW — dokumenten (Status: OK, nyckelord: COMMITS)
Status: OK.
## NX — avslut (Status: OK, nyckelord: granska)
Status: OK.

## FORSLAG
- Planritningsbredd 124 mm hittades inte som rect i produktionens PDF. Spec förväntade "planritningen 12,4 m = 124 mm (±1 %)". Antingen ritar `planritning_inomhus` inte husets exteriör (utan inomhusyta med andra mått), eller så har spec blandat ihop måttet. Föreslår en liten utredning som avgör vad planritningen faktiskt ska visa för kundflödet — och om spec-texten bör uppdateras.
- `scripts/e2e_prod.py` mot `0188 MARUM` misslyckades tre gånger i rad med `Page.goto Timeout 30000ms` (sidan `https://startklart.ai/` laddades inte inom 30 s). Fjärde försöket (efter ny `chrome_preflight`) OK. Föreslår en inbyggd "ny profil + preflight"-retry i `e2e_prod.py` när `Page.goto` tajmar — i dag kräver det manuell omstart.
- Spec-raden för punkt (d) i NV bad om `planritningen 12,4 m = 124 mm`. Om detta ska bli ett framtida test behövs en spec-överenskommelse om vad som är "husets långsida" i planritning_inomhus (byggnadsgräns eller inner-yta).
