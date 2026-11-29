# Session 539 — 23 fallna tester i 8 filer stoppade deploy 536. Klassa varje fel: avsiktlig andring (Max-beslut i dag) -> anpassa testet; regression -> ratta koden. Pa main. Ingen deploy.

Underlag: output/korningar/536/rapport.md (avsnitt AEZ och Forslag), output/beslutslogg.md (rader 2026-11-14), specarna output/spec/528*_*.md, 531_pil_etikett.md, 532_sidnamn.md, 537_planritning_namnruta.md, 538_namnruta_kommun.md. Las om den har filen efter varje kontextsammanfattning. Rapportera under AFE, AFF, AFG, exakt de och inga andra.

Max-beslut i dag som andrar beteende (allt annat ska vara oforandrat):
- 528/528b: innervaggens avstand anges exakt ('0,65 m', tva decimaler) nar innervagg_avstand_m finns; annars som fore.
- 531: etiketter placeras vid egen pil.
- 532: vanster/hoger sett framifran (bara vanster och hoger byter plats); textraden under planritningen 'Innervägg <avst> m <väderstreck> om eldstaden (<sida> sett framifrån).' ('< 1 m' nar avstand saknas).
- 537/538: planritningen har namnruta, norrpil, skalstock, A3 vid behov; kommun '—' om saknas.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. data/regler, docs/regler, hooken och .claude/ rors inte.
- Tillatna andringar: de 8 testfilerna (bara for fel som klassats som avsiktlig andring, med Max-beslutet angivet per assert) och produktionskod i startklart/rules/placering_zoner.py, startklart/generators/planritning_inomhus.py, static/js/eldstad.js (bara for fel klassade som regression; ?v= hojs om static andras).
- Ett fel som varken ar en foljd av Max-besluten ovan eller en uppenbar regression: STOPP for det felet, beskriv.
- HELA SVITEN KORS INTE (det gor deployen).

## AFE — klassning och rattning
Krav output/ko/536/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).
Kor de 8 filerna med lokal server (samma lage som sviten): tests/test_genomforing_410.py tests/test_ingen_fraga_vid_yttervagg_332.py tests/test_innervagg_etikett_361.py tests/test_innervagg_klipp_480.py tests/test_innervagg_server_356.py tests/test_pdf_layout_370.py tests/test_pil_innervagg_369.py tests/test_rad_som_pil_367.py.
Tabell i rapporten: test | assert (fil:rad) | fore/efter-varde | orsak (commit och session, via git bisect eller git log -p) | klass (AVSIKTLIG + vilket Max-beslut / REGRESSION) | atgard.
Sarskilt: test_ingen_fraga_vid_yttervagg_332 (tre_avstand_m ger ca 12,8 i stallet for 0 vid yttervaggen) och test_pil_innervagg_369 (fyra '< 1 m' i PDF:en i stallet for tva) ar troliga regressioner — utred forst.
Atgarda. Kor sedan de 8 filerna + test_innervagg_knappar_528b, test_innervagg_matt_528, test_pil_etikett_531, test_sidnamn_532, test_planritning_namnruta_537, test_namnruta_kommun_538, tests/test_plan*.py, tests/test_placering*.py, tests/test_*innervagg*.py, tests/test_pil*.py, tests/test_rad*.py, tests/test_pdf_layout*.py, test_cacheversion_519 med lokal server. 0 failed, inga nya skipped.
Om nagon atgard andrar planritningen: generera om output/exempel_538/bild.py till output/exempel_539/ och beskriv bilden.
Commit + push main.
Nyckelord: REGRESSION.

## AFF — dokument
STATUS.md '## Session 539 (2026-11-14) — Tester efter deploy-STOPP 536' overst, 'Senast uppdaterad: 2026-11-14 (session 539)', under 20000 byte; test_docs_storlek.
Nyckelord: STATUS.

## AFG — avslut
spegla_docs.py. Servern stoppad. granska.py --session 539 --bas <HEAD fran AFE, 40 tecken> sist; rapporten aven till output/korningar/539/rapport.md. Skriv ordet granska.
Nyckelord: granska.
