**Dod kod i utanpaliggande-grenen**:
`startklart/generators/fasadritning.py:1694-1695` har kvar
`elif d.get('skorsten_over_nock_m') is None: d['skorsten_over_nock_m'] = 1.0`
for utanpaliggande rokkanal. Inga testfall satter `None` for
utanpa-flodet (alla fixtures satter 1.0 explicit), saa raden ar dod
for riktiga anvandarflodet. Kan ryckas ihop med en ValueError i
stallet, eller utanpa-fallet kan falla tillbaka pa NVI fall 3.
Behovs inte nu.
**Playwright-asserten `tests/test_hojdreglage_449.py:98-99`** star
kvar som `assert start['ny_t'] == '1,0'` / `float(start['ny_r']) == 1.0`
— hooken blockerade uppdatering eftersom prompten inte namngav filen
i "Tillatna testandringar:". Testet ar `_SKIP`'at utan server, saa
det gronar i default-kornings-konfigen. Nasta spec som rorar
skorstens-reglaget bor lista `tests/test_hojdreglage_449.py` i
"Tillatna testandringar:" saa raden kan rattas till
`assert start['ny_t'] == ''` och raden med `ny_r` tas bort (browsern
valjer midpoint 1.65 utan value-attribut, saa float-jamforelse
blir instabil).
**eldFasadVisaJustera-fallback (eldstad.js:2459)**: nar `so.value`
ar tom och `_eldFasadNvi.hojd` anvands, satts `over_nock = hojd` —
men `_eldFasadNvi.hojd` ar `nvi_min_over_taktackning_m`, inte
`skorsten_over_nock_m`. Blir fel enheter. I det normala flodet
uppdateras `so.value` redan av forhandsvisningen (ln 2748-2751), saa
felet ar bara en kort stund om anvandaren klickar Justera innan
forsta forhandsvisningen svarat. Byta fallback mot att anvanda
`meta.skorsten_over_nock_m` som senaste kanda varde.
