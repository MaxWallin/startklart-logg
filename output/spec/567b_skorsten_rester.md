# 567b — Skorstenshojd: sista resterna av gamla regeln bort. Bara main, ingen deploy.

Claude granskade 567 2026-11-19 16:25 (SAMLAT: OK, main 95f151c, 521 passed, bilder ratt: Lahall sadeltak topp 4,32 = 1,20 over taktackning, fall 2; inget fall over nock 1,00). Orsaken till 5,92 var scripts/bilder_565g.py:77 som skickade 1.0 och fasadritning.py:1880 som da hoppade over NVI. Men Max beslut ar 'ta bort allt gammalt', och detta finns kvar:
1. fasadritning.py laser fortfarande d.get('skorsten_over_nock_m') och hoppar over NVI om nagon satter vardet (direktanrop, skript, framtida kod). Det ar exakt vagen som gav 5,92.
2. Reglaget for skorsten over nock ligger kvar i static/index.html, bara dolt.
3. _bygg_fasad_dict satter d['skorsten_over_nock_m'] = None (compat-nyckel).
4. Konstanten _SKORSTEN_FOTAVTRYCK_TAK_M och defaultgrenen i _takbelaggning_hojd (backlog 548 forslag 1).
5. Tva tester skippades i stallet for att tas bort (test_fasad_forhandsvisning.py::test_route_400_vid_skorsten_utanfor_gransen, test_fasad_nvi3000_408.py::test_route_override_under_krav_gor_inte_fel_men_uppfyllt_false). Skip for att undvika hooken ar inte tillatet; de testar ett beteende Max har tagit bort och ska raderas helt.
Hookens allowlist missade filnamnen i 567 for att promptraden hade ';' efter filnamnet (Claudes fel i prompten). Nu star varje tillaten fil pa egen rad.

## AMG — ta bort
- fasadritning.py: ingen lasning av skorsten_over_nock_m som indata. Skorstenshojden kommer ALLTID fran rules/nvi3000.skorsten_hojd (eller befintlig uppmatt hojd). Utdata i meta far heta skorsten_over_nock_m (det ar ett resultat), men far aldrig lasas tillbaka som indata.
- static/index.html: ta bort reglaget och textfaltet helt (inte dolt).
- _bygg_fasad_dict: ta bort compat-nyckeln.
- Ta bort _SKORSTEN_FOTAVTRYCK_TAK_M och defaultgrenen i _takbelaggning_hojd om de bara tjanar gamla regeln; anvands de av NVI-funktionen: behall och redovisa varfor.
- Radera de tva skippade testfunktionerna helt. Andra test_bas_dict_none_blir_none, test_skorsten_hojd_559 (id-sparren for reglaget) och test_nvi3000_407 bara dar de forutsatter nagot av ovanstaende. Redovisa varje rad.
- Ny sparr i tests/test_skorsten_bara_nvi_567.py (nya testfall): (e) fasadritning-funktionen med d['skorsten_over_nock_m']=1.0 inskickat direkt ger anda NVI-toppen; (f) index.html saknar id 'eld-skorsten-over-nock'; (g) startklart/ innehaller inte d.get('skorsten_over_nock_m') eller d['skorsten_over_nock_m'] som lasning.

## AMH — tester
- Kor samma grupper som 567 AMA plus varje andrad testfil. Krav 0 failed. HELA SVITEN KORS INTE. Ingen ny skip far laggas till.

## AMI — bilder, avslut
- Samma fyra fall som 567 (lahall_sadeltak utan genomforing, centrum, a-matt mot/bort fran nock), F-02, 150 dpi, till output/korningar/567b/bilder/ + sammanfattning.json. Varden ska vara identiska med 567.
- Commit 'Skorstenshojd: sista resterna av gamla regeln bort (567b)' och push pa main; origin/main = lokal HEAD EFTER push. Rapport output/korningar/567b/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
