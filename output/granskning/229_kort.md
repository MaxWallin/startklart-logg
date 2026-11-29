# Kort granskning session 229

## COMMITS
158b167 feat(session229): rivningsflodet - handlingarna som zip och nedladdningssida

## FALLNA KOMMANDON
- 2026-10-20T22:12:57Z exit=2 python3 scripts/baslinje.py
- 2026-10-20T22:20:41Z exit=141 git log --oneline --all -- startklart/rules/fasad.py startklart/routes/eldstad.py
- 2026-10-20T22:21:25Z exit=1 ls /Users/max/StartKlart/output/e2e_229/eldstad_0160/falt_steg4.txt
- 2026-10-20T22:23:20Z exit=1 python3 scripts/e2e_rivning_229.py
- 2026-10-20T22:23:59Z exit=1 python3 scripts/e2e_rivning_229.py
- 2026-10-20T22:25:05Z exit=1 python3 scripts/e2e_rivning_229.py
- 2026-10-20T23:25:45Z exit=1 ls /tmp/claude-df35-cwd
- 2026-10-20T23:27:03Z exit=1 python3 -m pytest tests/test_rivning_bedomning_227.py::test_rivning_bedomning_kombi\[utanfor+lovfri+kultur-False-True-Tr
- 2026-10-20T23:27:39Z exit=1 python3 -m pytest tests/test_rivning_heltal_snurra_227.py::test_btn_gen_visar_snurra_tills_fetch_klart -v
- 2026-10-20T23:28:36Z exit=1 python3 -m pytest tests/test_rivning_heltal_snurra_227.py::test_btn_gen_visar_snurra_tills_fetch_klart -v

## SVITEN
- 2026-10-20T23:16:22Z  1 skipped (hel svit)

## TESTANDRINGAR
- Write tests/test_rivning_zip_229.py (ny)
- Write tests/test_rivning_nedladdning_229.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## MG — baslinje
## MH — zip och nedladdning
## MI — kontroll
## MJ — avslut

## FORSLAG
1. **Snurra-test timing-känslighet** (S, Claude): `tests/test_rivning_heltal_snurra_227.py::test_btn_gen_visar_snurra_tills_fetch_klart` byter 50 ms setTimeout mot `wait_for_function` som läser `inner.innerHTML` kontinuerligt tills `spin` eller tidsgräns 2 s. Nytta: stabilt över olika webbläsarmiljöer. Risk: ingen.
2. **Deploy av 227+228+229** (S, Max avgör): rivningsflödet har nu pilotruta, heltalfilter, snurra, rätta avgiftstexter, rätta ord ("rör", "skick") och nu zip-nedladdning som i eldstadsflödet. Max avgör när det är läge att driftsätta. Risk: ingen känd (ingen migration, inga infra-ändringar).
3. **Kundguide i rivningens zip** (M, Max): Eldstadens zip innehåller `kundguide.pdf` först. Rivningens zip saknar fortfarande kundguide (ingen rivningsguide genereras). Nästa naturliga steg i att samla upp eldstadsflödets kundupplevelse — kräver att `generate_kundguide_rivning` byggs (förslag 6 i 224-utredningen).
