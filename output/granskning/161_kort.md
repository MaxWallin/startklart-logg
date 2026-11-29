# Kort granskning session 161

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-16T07:25:50Z exit=2 python3 scripts/baslinje.py
- 2026-10-16T07:27:53Z exit=1 python3 /Users/max/StartKlart/scripts/snapshot_161.py
- 2026-10-16T07:31:50Z exit=1 python3 -m pytest tests/test_fasad_steg2.py tests/test_frontend_eldstad_behavior.py -v --no-header
- 2026-10-16T07:33:50Z exit=1 grep -n KUNDFLODE\\\|kundflode\\\|_KUNDFLODE /Users/max/StartKlart/tests/test_frontend_eldstad_behavior.py
- 2026-10-16T07:58:19Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-16T07:39:45Z  2181 passed, 1 skipped, 54 warnings in 788.58s (0:13:08)

## TESTANDRINGAR
- Write tests/test_stegmatare_rokkanal.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. **Dropp `fasad_rokkanal_typer`-fältet ur `/api/actions/kommunkrav/<kod>` på sikt**: fältet är idag fallback (klienten föredrar `fasadritning_niva_per_rokkanal`). Den auktoritativa källan är `startklart/data/byggr/<kod>.json` + `startklart/rules/fasad.py`. Att ta bort fallbacken (och tillhörande `fasad_rokkanal_typer` i `startklart/rules/kommunkrav.py`) tar bort motsägelsen i API-svaret som påpekades i session 159 (BF). Risk: låg; klienten läser redan den auktoritativa kartan först. Kräver bevis-sökning för andra läsare av `fasad_rokkanal_typer`.
2. **Återanvänd `eldStegmatareSynka()` när `_KUNDFLODE` eller `ELD_KOMMUNKRAV` byter värde**: idag anropas den bara vid rökkanal-byte och panel-byte. Om kommunkrav kommer in sent från API:et (`eldFetchKommunkrav`) kallas redan `eldUpdateRokkanal` som nu bygger om stegmätaren — men om `_KUNDFLODE` sätts sent kan stegmätaren hänga kvar på 4 steg tills nästa interaktion. Nytta: eliminerar en tänkbar visningsmiss. Risk: låg.
3. **Separata selectors för `steg4.png` före och efter förhandsvisningen**: idag ersätts `steg4.png` av `_fyll_fasad_steg4`. Att skriva både `steg4_fore.png` (direkt efter inträde i panelen) och `steg4_efter.png` (efter bildladdning) gör det lättare att fånga en regression där förhandsvisningen tar extra lång tid. Nytta: felsökning; risk: fler artefakter per körning.
