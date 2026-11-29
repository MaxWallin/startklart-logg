# Kort granskning session 602b

## COMMITS
70daf3f Lulea planritning 1:100 (602b)

## FALLNA KOMMANDON
- 2026-11-22T21:33:37Z exit=1 ps -E -o pid\,command
- 2026-11-22T21:34:10Z exit=2 grep -l ERSN\\\|Ersn /Users/max/StartKlart/scripts/
- 2026-11-22T21:34:26Z exit=2 grep -oE curl\[\^\"\]\{0\,500\}2580\[\^\"\]\{0\,500\} /Users/max/StartKlart/output/korningar/602/claude.jsonl
- 2026-11-22T21:34:33Z exit=2 grep -oE curl.\{10\,400\}eldstad /Users/max/StartKlart/output/korningar/602/claude.jsonl

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_plan_skala_602b.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ASM — Kartlagg
Status: OK
## ASN — Ratta
Status: OK
## ASO — Tester och bilder
Status: OK
## ASP — Avslut
Status: OK

## FORSLAG
- ERSNAS 18:22 ryms inte pa A2 vid 1:100. For att fa en PDF-planritning for Lulea kan vi antingen (a) tillata A1-papper som ytterligare fallback, eller (b) rotera byggnaden mot norr innan AABB berakningen sa att den smala sidan hamnar vertikalt. Alternativ (b) kraver andring i `_draw_planritning_content` (redan anvander `display_coords` transformerade med minx/miny, men ingen rotation). Fraga Max om nasta steg; Luleas e-tjanst godtar inte andra skalor an 1:100.
- `_falt_skalor(_bilagekrav, 'plan')`-regeln i `eldstad.py:909` hittar bara `id='plan'` — flera profiler anvander `id='planritning'`. Det gor att "falt-baserad" plan_skala inte triggas for de profilerna (2580, 0186). Innan 602b spelade det ingen roll (auto_skala tog over); efter 602b anvander 2580 strikt plan_skala. Overvag att lagga till `'planritning'` i uppslaget for att gora konfigurationen enhetlig, men bar skilt pa `plan_skala`-strikt och fallback-skalor.
- `plan_skala_strikt` lamnar auto_skala avstangd nar ett strikt varde satts. Det kan vara klokt att logga en INFO-rad nar byggnaden inte ryms och STOPP triggas, sa kundservice ser orsaken utan att kolla API-svaret.
