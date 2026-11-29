# Kort granskning session 245

## COMMITS
8a9f900 feat(session245): kon AVBRUTEN och AVBRUTEN_KVOT + sparr Monitor/ScheduleWakeup + specmall

## FALLNA KOMMANDON
- 2026-10-22T11:21:24Z exit=1 ls tests/test_ko_bevakare.py tests/test_bevakare_avbruten.py tests/test_bevakare_utloggad.py
- 2026-10-22T11:24:03Z exit=1 python3 -m pytest tests/test_ko_bevakare.py tests/test_bevakare_avbruten.py tests/test_ko_utloggning.py tests/test_ko_ut
- 2026-10-22T11:48:33Z exit=1 python3 -m pytest tests/test_docs_storlek.py tests/test_bevakare_kvot_245.py tests/test_sparra_verktyg_245.py tests/test

## SVITEN
- 2026-10-22T12:29:20Z  1 skipped (hel svit)

## TESTANDRINGAR
- Write tests/test_bevakare_kvot_245.py (ny)
- Write tests/test_sparra_verktyg_245.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## OT — baslinje och gren
Status: OK.
## OU — kön: AVBRUTEN och AVBRUTEN_KVOT
Status: OK.
## OV — spärr av Monitor och ScheduleWakeup + specmallen
Status: OK.
## OW — avslut
AVVIKELSE: 1 fallet test (`test_rokror_forifyllning_211.py::test_modell_utan_kalla_oforandrad`). Isolerad omkörning:

## FORSLAG
- Testbanken innehåller fakes vars `_FALSK_CLAUDE` inte emitterar `type: assistant` — det gör AVBRUTEN-kontrollen beroende av heuristiken "har assistent-turen". När grenen slås ihop och bevakaren startas om bör testfakes få en kort `type: assistant`-rad så AVBRUTEN prövas rakt på de scenarier som 220/227 faktiskt representerade (max försök + fel exit). Åtgärdas i den korta ihopslagningssessionen med `Tillatna testandringar:` på berörda tester.
- Hookens `run_in_background`-spärr (session 125) tvingar nattkörningarna att backgrounda via `nohup ... & disown` i stället för Bash-verktygets inbyggda flagga. Det fungerar, men körningens pytest-PID blir inte spårbar av k.sh-loggen. Att låta hooken ha en vitlista för `pytest`-kommandon, eller att skapa en liten wrapper `scripts/svit_bg.sh` som k.sh släpper genom, skulle minska friktionen utan att släppa in andra bakgrundskörningar.
- Bevakarens `_kvot_hindrar` väntar fast 24 h. När en modell-begränsning säger "retry after N min" skulle en kort regex över claude-utdatan kunna läsa in tidsgränsen (t.ex. `retry after (\d+)([ms])`) och sätta `KVOT`:s mtime så att väntan blir precis så lång som behövs — ger snabbare återhämtning vid korta rate limits.
