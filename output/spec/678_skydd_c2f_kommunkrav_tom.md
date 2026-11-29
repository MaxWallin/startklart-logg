# Session 678 — Skydd C2f: /api/actions/kommunkrav/{kod} slutar skicka fasaddata (tom vitlista). Pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BEY, BEZ, exakt de och inga andra.

## Bakgrund
Max 2026-11-28: C2f Godkanns, C2d/C2e utgar. 676 (output/korningar/676/rapport.md - las BEU 2 och BEV C2f) visade att ingen JS laser ELD_KOMMUNKRAV eller nycklarna fasadritning_niva_per_rokkanal, fasad_rokkanal_typer, fasad_text. Routen skickar dem anda (startklart/routes/actions.py get_kommunkrav + startklart/skydd/urval.py VITLISTA). Minsta andring med samma skydd: routen finns kvar (sync-punkt for ca 20 e2e-skript och Playwright-tester, tak/spar-rakning oforandrad) men svarar {}. Ingen JS-andring: eldFetchKommunkrav far {} (truthy) och anropar eldUpdateRokkanal som forut.

## BEY — andring
1. Finns output/ko/677/PAGAR utan KLAR eller AVBRUTEN: STOPP. git status ren pa main, git pull --ff-only (4f4bf8c eller senare).
2. startklart/skydd/urval.py: VITLISTA = () och docstring uppdaterad (session 678: ingen JS laser kommunkrav sedan 671; routen ar bara sync-punkt). filtrera behalls.
3. startklart/routes/actions.py get_kommunkrav: efter tak-kontrollen returneras {} direkt; _krav_for/_fasad_per_rok anropas inte i routen. Ta bort importer som blir oanvanda i actions.py (grep forst att de inte anvands i filen). 404 for kod som borjar med '_' och 429-logiken oforandrade.
4. Ny tests/test_skydd_678.py: (a) GET kommunkrav for 0160, 2321, 2580 -> 200 och json == {}; (b) _grund -> 404; (c) svaret innehaller inte strangarna fasad_text, fasad_rokkanal_typer, niva_per_rokkanal.
5. tests/test_js_regellogik.py: lagg till 'fasad_text' och 'fasad_rokkanal_typer' i _FORBJUDET (bara tillagg).
6. grep -rn 'kommunkrav' startklart/ (utom routes/actions.py och skydd/): redovisa att ingen annan serverkod laser routens svar.
Nyckelord: tomvitlista.

## BEZ — tester, svit och commit
1. Riktat: tests/test_skydd_678.py tests/test_skydd_632.py tests/test_skydd_632b.py tests/test_js_regellogik.py tests/test_kommunkrav.py tests/test_fasad_steg2.py tests/test_stegmatare_rokkanal.py tests/test_ag2_pilotrutan.py tests/test_genomforing_steg_577.py tests/test_skorsten_bredd_529.py (lokal server, MEJL_TRANSPORT=mock). Faller ett befintligt test pa att det laser nycklarna ur routens svar: andra forvantningen (inom mandatet, diff i rapporten). Faller det av annat skal: regression, ratta koden.
2. Sviten EXAKT EN GANG: bash scripts/svit.sh 678. Godkant: failed == 0 eller bara kanda instabila (362, 475, 463, 355, 532).
3. Grona: commit pa main ('Ko 678: Skydd C2f kommunkrav-routen skickar ingen fasaddata') och git push origin main. Annars: spara git diff + nya filer till output/parkerat_678/, git checkout -- . och ta bort nya filer, STOPP.
4. Redovisa git show --stat HEAD.
Nyckelord: SAMLAT.
