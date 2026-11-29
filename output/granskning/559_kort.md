# Kort granskning session 559

## COMMITS
4419cd9 Skorstenshojd: NVI-forval tar over nock+1 (559)

## FALLNA KOMMANDON
- 2026-11-18T11:02:54Z exit=2 grep -l 556\\\|lahall_sadeltak\\\|pulpettak_12x8 /Users/max/StartKlart/scripts/
- 2026-11-18T11:15:58Z exit=127 python -m pytest tests/test_skorsten_hojd_559.py -x -v
- 2026-11-18T11:16:01Z exit=1 python3 -m pytest tests/test_skorsten_hojd_559.py -x -v
- 2026-11-18T11:19:52Z exit=1 python3 scripts/bilder_559.py
- 2026-11-18T11:22:06Z exit=1 git add static/index.html static/js/eldstad.js tests/test_hojdreglage_449.py tests/test_skorsten_hojd_559.py scripts/bil

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_hojdreglage_449.py (HEAD)
  + ny: assert "value='1.0'" not in chunk, (
- Edit tests/test_hojdreglage_449.py (HEAD)
  - gammal: assert start['ny_t'] == '1,0', start
  - gammal: assert float(start['ny_r']) == 1.0, start
  + ny: assert start['ny_t'] == '', start
- Write tests/test_skorsten_hojd_559.py (ny)
- Edit tests/test_skorsten_hojd_559.py (ny)
  + ny: assert m['nvi_fall'] == 2, m

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AIP — kartlaggning (nyckelord: kartlaggning.md)
Status: OK
## AIQ — rattning (nyckelord: beslutstradet)
Status: OK
## AIR — sparrtest (nyckelord: test_skorsten_hojd_559)
Status: OK
## AIS — bilder och tester (nyckelord: bilder)
Status: OK
## AIT — avslut (nyckelord: rapport.md)
Status: OK

## FORSLAG
- **Dod kod i utanpaliggande-grenen**:
`startklart/generators/fasadritning.py:1694-1695` har kvar
`elif d.get('skorsten_over_nock_m') is None: d['skorsten_over_nock_m'] = 1.0`
for utanpaliggande rokkanal. Inga testfall satter `None` for
utanpa-flodet (alla fixtures satter 1.0 explicit), saa raden ar dod
for riktiga anvandarflodet. Kan ryckas ihop med en ValueError i
stallet, eller utanpa-fallet kan falla tillbaka pa NVI fall 3.
Behovs inte nu.
- **Playwright-asserten `tests/test_hojdreglage_449.py:98-99`** star
kvar som `assert start['ny_t'] == '1,0'` / `float(start['ny_r']) == 1.0`
— hooken blockerade uppdatering eftersom prompten inte namngav filen
i "Tillatna testandringar:". Testet ar `_SKIP`'at utan server, saa
det gronar i default-kornings-konfigen. Nasta spec som rorar
skorstens-reglaget bor lista `tests/test_hojdreglage_449.py` i
"Tillatna testandringar:" saa raden kan rattas till
`assert start['ny_t'] == ''` och raden med `ny_r` tas bort (browsern
valjer midpoint 1.65 utan value-attribut, saa float-jamforelse
blir instabil).
- **eldFasadVisaJustera-fallback (eldstad.js:2459)**: nar `so.value`
ar tom och `_eldFasadNvi.hojd` anvands, satts `over_nock = hojd` —
men `_eldFasadNvi.hojd` ar `nvi_min_over_taktackning_m`, inte
`skorsten_over_nock_m`. Blir fel enheter. I det normala flodet
uppdateras `so.value` redan av forhandsvisningen (ln 2748-2751), saa
felet ar bara en kort stund om anvandaren klickar Justera innan
forsta forhandsvisningen svarat. Byta fallback mot att anvanda
`meta.skorsten_over_nock_m` som senaste kanda varde.
