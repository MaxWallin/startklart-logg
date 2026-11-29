# Kort granskning session 251

## COMMITS
9ea5e4b docs: ihopslagning natt/2026-10-22 (session 251)

## FALLNA KOMMANDON
(inga)

## SVITEN
- 2026-10-22T13:17:32Z  2594 passed, 1 skipped, 59 warnings in 1970.21s (0:32:50)
- 2026-10-22T13:17:36Z  2594 passed, 1 skipped, 59 warnings in 1970.21s (0:32:50)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## PP — förkontroll
Status: OK.
## PQ — ihopslagning
Status: OK.
## PR — avslut
Status: OK.

## FORSLAG
- Granskningens FALLNA KOMMANDON blandar här in session 245:s arkivlogg (eftersom bas-commit `53e1799` ligger före dessa) och tvingar session 251:s rapport att redovisa fel som inte uppstod i den egna körningen. En flagga `--sedan-timestamp` i `scripts/granska.py` (eller att `--bas` tolkas som "logg sedan commit-tid") skulle göra att ihopslagningssessioner slipper upprepa den föregående sessionens fallna kommandon.
- Hookens `run_in_background`-spärr tvingar också denna typ av korta sessioner att backgrounda pytest via `nohup`. En vitlista i `scripts/hooks/sparra_kommando.py` för kommandon vars tool_input börjar med `bash scripts/k.sh bash -c "python3 -m pytest tests/` (eller en liten `scripts/svit_bg.sh`) skulle låta spec-mallens exakta kommandorad fungera utan att släppa in andra bakgrundskörningar.
- `scripts/granska_kort.py` körs idag bara av bevakaren efter `KLAR`. När en människa (eller ihopslagningssession som denna) kör `granska.py` direkt saknas `_kort.md`-sammanfattningen. Att låta `granska.py` automatiskt kedja `granska_kort.py` om `output/korningar/<NNN>/claude.jsonl` finns skulle göra kortrapporten tillgänglig för alla sessioner, inte bara de som gått genom kön.
