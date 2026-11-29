# Avslutsrapport session 444 — StartKlart OS: kvalitetspass

Spec: `output/spec/444_os_index_kvalitetspass.md` (3625 B, kontrollerad med `bash scripts/k.sh wc -c`). HEAD vid start lokalt = origin/main = `4d1e31e48368342826cafa1e6bb03eed6437bebf`.

## RH — baslinje och metod — Status: OK

- `git switch main` → `Already on 'main'`.
- `git pull --ff-only` → `Already up to date.`.
- HEAD = origin/main = `4d1e31e48368342826cafa1e6bb03eed6437bebf` (40 tecken).
- Skript: `output/os_444/kallkontroll.py` listar alla kallhanvisningar (fil och fil:rad, placeholders med `*`, `<...>`, `?` och `/opt/`-prefix hoppas over) och kontrollerar fil-existens + att radnummer <= filens antal rader.
- Baslinje: 568 kallhanvisningar granskade, 23 trasiga (bl.a. `static/eldstad.js`, `startklart/resolver.py`, `migrate.py`, `startklart/config.py`, `startklart/lantmateriet.py`, `playwright_origins_bas.txt`).

```
$ bash scripts/k.sh git log -1 --format='%H %h %s'
4d1e31e48368342826cafa1e6bb03eed6437bebf 4d1e31e docs: uppdatera CLAUDE.md och STATUS.md
$ bash scripts/k.sh python3 output/os_444/kallkontroll.py; echo "Exitkod: $?"
Exitkod: 1
Totalt antal kallhanvisningar: 568
Trasiga: 23
```

Nyckelord: BASLINJE.

## RI — kvalitetspass — Status: OK

Alla 31 kategorier granskade mot `output/beslutslogg.md`, `output/natt/backlog.md`, `output/spec/START_ny_chatt_2026-11-06.md`, `output/spar/drift/LAGE.md` och `STATUS.md`. Rattningar per kategori loggade i `output/os_444/andringar.md`.

Huvudrattningar:
- `delprojekt-sneddragning`: Sparr 434 avser ALL ny skorsten tills `skorsten_genomforing` ar facit (Max 2026-11-06 21:35, `output/beslutslogg.md:141`), inte bara befintlig. Befintlig-beslutet 2026-11-06 13:15 (rad 130) ar separat. Sessioner 410, 411, 414, 416, 424 tillagda. "0,66 m fran vagg"-lardomen struken.
- Produktion `12d20b3` -> `8aaf848` (deploy 428 -> 446) i: spar-drift, spar-produkt, spar-affar, flode-eldstad, flode-rivning, delprojekt-befintlig-skorsten, delprojekt-pilot, delprojekt-kundflode-bankid, delprojekt-deploy-och-hosting.
- Nya sessioner tillagda: 436, 443, 445, 446 och 438/440.
- `kategorier.json`: foralder for kommunerna taby/norrtalje/vallentuna/osteraker/danderyd bytt fran `spar-affar` till `spar-fakta` (kommunkrav ar Fakta).
- `## Senast granskad` + `2026-11-07 session 444` sist i varje kategori-md.
- Regelexpert granskade regel-/kommun-kategorierna, svaret i `output/granskning_regel/444.md`: alla PBL/PBF-pastaenden OK; BBR/BFS 2024:7/8 ej i kalla men redan flaggat i backlog; NVI 3000 beskrivs korrekt som branschpraxis.

```
$ bash scripts/k.sh cat output/granskning_regel/444.md | head -6
# Regelexpertgranskning session 444

Underlag: 10 OS-filer under `docs/os/`.
Kallor lasta: `docs/regler/kallor/kallor_metadata.json` (2026-11-07), `pbl_2010_900.txt`, `pbf_2011_338.txt`, `kontrollplan_eldstad_akersberga.md` samt `data/regler/*.json`.

## regel-pbl-pbf.md
```

Tabell (kategori | antal andringar | antal beslut | antal oppna fragor):

| kategori | andringar | beslut | oppna fragor |
|----------|-----------|--------|--------------|
| spar-drift | 6 | 5 | 4 |
| spar-produkt | 4 | 6 | 5 |
| spar-fakta | 5 | 5 | 5 |
| spar-affar | 3 | 4 | 5 |
| flode-eldstad | 4 | 6 | 4 |
| flode-rivning | 7 | 5 | 1 |
| regel-pbl-pbf | 7 | 4 | 2 |
| regel-bbr-bfs | 1 | 2 | 1 |
| regel-nvi-3000 | 2 | 3 | 4 |
| regel-kontrollplan | 3 | 2 | 1 |
| regel-produktregister-dop | 2 | 4 | 2 |
| kommun-taby-0160 | 4 | 2 | 1 |
| kommun-norrtalje-0188 | 3 | 2 | 1 |
| kommun-vallentuna-0115 | 3 | 2 | 0 |
| kommun-osteraker-0117 | 3 | 1 | 0 |
| kommun-danderyd-0162 | 3 | 4 | 1 |
| delprojekt-sneddragning | 5 | 3 | 2 |
| delprojekt-befintlig-skorsten | 5 | 3 | 1 |
| delprojekt-fasadritning | 2 | 3 | 4 |
| delprojekt-planritning | 2 | 3 | 2 |
| delprojekt-situationsplan | 5 | 3 | 0 |
| delprojekt-kundflode-bankid | 4 | 2 | 2 |
| delprojekt-pilot | 2 | 3 | 3 |
| delprojekt-pilotkod | 2 | 2 | 1 |
| delprojekt-regelgaranti | 4 | 3 | 2 |
| delprojekt-ko-och-natt | 3 | 3 | 3 |
| delprojekt-deploy-och-hosting | 6 | 4 | 1 |
| delprojekt-oberoende-av-macen | 2 | 3 | 2 |
| delprojekt-testmiljo | 4 | 1 | 1 |
| delprojekt-startklart-os | 5 | 2 | 2 |
| delprojekt-fas2-ombud | 2 | 2 | 2 |

Nyckelord: kallkontroll.

## RJ — prov och avslut — Status: OK

- Kallkontroll efter rattningar: 609 kallhanvisningar, 0 trasiga.

```
$ bash scripts/k.sh python3 output/os_444/kallkontroll.py; echo "Exitkod: $?"
Exitkod: 0
$ bash scripts/k.sh grep -E '^(Totalt|Trasiga)' output/os_444/kallkontroll.txt
Totalt antal kallhanvisningar: 609
Trasiga: 0
```

- Nya `tests/test_os_kvalitet_444.py` (3 tester): varje .md har `## Senast granskad`, sneddragningsfilen innehaller inte "sparr 434 ... for befintlig skorsten" som orsak, varje kallhanvisning med `fil:rad` pekar pa en existerande fil.

- Testkorning (nya + 442 + docs_storlek):

```
$ bash scripts/k.sh python3 -m pytest tests/test_os_kvalitet_444.py tests/test_os_index_442.py tests/test_docs_storlek.py -v
...
tests/test_os_kvalitet_444.py::test_senast_granskad_i_varje_kategori PASSED [  7%]
tests/test_os_kvalitet_444.py::test_sneddragning_inte_bara_for_befintlig_skorsten PASSED [ 14%]
tests/test_os_kvalitet_444.py::test_varje_kallhanvisning_fil_pekar_pa_existerande_fil PASSED [ 21%]
tests/test_os_index_442.py::test_kategorier_giltig_json PASSED           [ 28%]
tests/test_os_index_442.py::test_unika_id PASSED                         [ 35%]
tests/test_os_index_442.py::test_md_fil_per_kategori_med_alla_rubriker PASSED [ 42%]
tests/test_os_index_442.py::test_beslut_har_kalla PASSED                 [ 50%]
tests/test_os_index_442.py::test_inga_personnummer_eller_okand_epost PASSED [ 57%]
tests/test_os_index_442.py::test_regel_id_som_namns_finns_i_data PASSED  [ 64%]
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED      [ 71%]
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED      [ 78%]
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED         [ 85%]
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED [ 92%]
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED [100%]

============================== 14 passed in 0.33s ==============================
```

- Commit och push: `docs: StartKlart OS kvalitetspass (session 444)` med `docs/os/`, `tests/test_os_kvalitet_444.py`, `STATUS.md` (session 443 flyttad till `docs/status_arkiv.md`). 35 filer, 358 insertions, 116 deletions.

```
$ bash scripts/k.sh git log -1 --format='%H %h %s'
6f8db29f9ef8635f01ed411124101ea2e862e587 6f8db29 docs: StartKlart OS kvalitetspass (session 444)
$ bash scripts/k.sh git push origin main
   4d1e31e..6f8db29  main -> main
```

- Spegla docs: `Speglat 37 filer till /Users/max/StartKlart/output/docs`.
- `scripts/granska.py --session 444 --bas 4d1e31e`: `SKREV /Users/max/StartKlart/output/granskning/444.md`.
- VPS: ej kontrollerad (specen).

Nyckelord: granska.

## Forslag

- 442:s test `test_beslut_har_kalla` godkanner ocksa `CLAUDE.md`-strangen utan `.md`-andelse; test_os_kvalitet_444 kompletterar med fil-existens men hoppar over `git log`-rader och CLAUDE.md-paragrafreferenser. Om Max vill, ersatt fler `output/spec/START_ny_chatt_2026-11-06.md:NNN`-radreferenser med `output/beslutslogg.md:NNN` (rader i beslutsloggen ar mer stabila an i chatt-startfilen).
- `docs/os/kallor.md`: refererar artefakten `claude.ai/artifact/WXximj7ESKro1fcHgthxog` via `output/spec/START_ny_chatt_2026-11-06.md:171`; kolla efter deploy att den mockup-raden fortfarande stammer.
- `startklart/produktregister.py` finns inte som fil i repot; produktregistret ar en databastabell (Neon). `docs/ref/produktregister_dop.md` nämner det som tabellen `produktregister` + migrations. OS-filen `regel-produktregister-dop.md` pekar nu pa `startklart/dop/` + migrations; om Max vill att bruk av Neon-tabellen ska dokumenteras mer, foreslas en kort rad om `migrations/001_produktregister.sql` i `docs/ref/produktregister_dop.md`.

## HEAD

- HEAD lokalt: `6f8db29f9ef8635f01ed411124101ea2e862e587` (6f8db29).
- origin/main: `6f8db29f9ef8635f01ed411124101ea2e862e587` (6f8db29).
- VPS: ej kontrollerad.
