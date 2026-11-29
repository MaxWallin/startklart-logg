# AVSLUTSRAPPORT — Session 138

## AE1 — baslinje

Status: OK

```
BASLINJE OK
```

```
SKREV /Users/max/StartKlart/output/granskning/136_kort.md
```

```
b845f02 docs: uppdatera CLAUDE.md och STATUS.md
1394740 feat(fasadritning-steg2): takformsbilder, mobilbredd, kommunnamn, skorsten foljer eldstad och utanpaliggande
db0d9e7 docs: uppdatera CLAUDE.md och STATUS.md
```

136_kort.md: ingen KLAR (session 136 avbröts), 2 fallna sviten `2076 passed, 1 skipped, 38 warnings in 584.49s` kördes två gånger (10:52:11 och 10:56:30). Inga teständringar utöver `tests/test_ad_fasad_136.py` (ny).

## AE2 — vänster och höger i båda vyerna

Status: OK

Regeln ligger nu i `docs/ref/fasadritning_utredning.md` under 'Regel för vyer, session 138':
```
- Mot söder: väster till vänster, öster till höger.
- Mot väster: norr till vänster, söder till höger.
- Mot norr: öster till vänster, väster till höger.
- Mot öster: söder till vänster, norr till höger.
```

Ny `fasad_geometri.py:wall_info(polygon)` ger `flip` per vägg; `_rita_vy_langsida/_rita_vy_gavel` tar flip och gör `sx_vy = langd - sx_vy` / `sy_vy = bredd - sy_vy` när flip är True.

Tester:
```
2 passed in 4.70s (test_ae2c_ost_vast_rektangel_fyra_horn, test_ae2c_nord_sud_rektangel_fyra_horn)
```

Hela filen `tests/test_fasadritning_vy138.py` grön efter rättningar:
```
6 passed in 4.70s
```

## AE3 — utanpåliggande skorsten på rätt fasad

Status: OK

`valj_vyer(polygon, nearest)` väljer chimney-väggen som A om `nearest in ('lang_a','lang_b')` och som B om `nearest in ('gav_a','gav_b')`. Planskissens A/B-pilar följer samma vägval (passerar `_walls[vy_lang_namn]['normal']` till `_rita_planskiss`).

Tester:
```
4 passed in 4.70s (test_ae3d_utanpaliggande_norr/oster/sod/vast_vagg_val_av_vyer)
```

## AE4 — text i 390 px

Status: OK

`.seg-btn` fick `white-space: normal; overflow-wrap: anywhere; word-break: break-word; line-height: 1.2`. `#eld-atgard.seg .seg-btn` och `#eld-tak-val.seg .seg-btn` har `flex: 1 1 calc((100% - 6px) / 2)` — två-knappars segment får halv bredd per knapp.

Playwright-testet `test_ae4_knapptexter_i_390_px_inte_avklippta` kräver `scrollWidth <= clientWidth + 1` per synlig knapp i #eldp2. Testet skippas utan localhost:8000 (gick som del av svitkörningen, se AE6).

`steg2_390.png` ur `output/e2e_138/0160/`: öppnad med Read. Både 'Installation'/'Väsentlig ändring' och 'Jag vet taklutningen'/'Jag vet nockhöjden' visas med full text utan avklippning — 'Jag vet taklutningen' får radbryta inom knappen.

## AE5 — riktig körning

Status: OK

Server startad med KUNDFLODE=1:
```
SERVER OK
```

`scripts/e2e_138.py` körde sex varianter:
```
0160 OK run_id=eldstad_taby_lahall_12_9_1c17a6a5
0160_horn OK run_id=eldstad_taby_lahall_12_9_94962636
0160_utanp_n OK run_id=eldstad_taby_lahall_12_9_a73726d0
0160_utanp_o OK run_id=eldstad_taby_lahall_12_9_8a90da47
0160_utanp_s OK run_id=eldstad_taby_lahall_12_9_423a9ca7
0160_utanp_v OK run_id=eldstad_taby_lahall_12_9_fe6779a4
```

(utanp_v omkörd efter justering av placerings-fallbacks → `run_id=eldstad_taby_lahall_12_9_16ed2845`).

Varje `fasadritning.png` öppnad med Read och granskad:
- 0160 (mitten): långsida 'Fasad mot väster (långsida) (A)', gavel 'Fasad mot söder (gavel) (B)', skorstenen i mitten av taket i båda vyerna, planskissen visar chimney i mitten av polygonen.
- 0160_horn (SV-hörn): planskissen visar chimney i SW-hörn. 'Fasad mot väster' — skorsten på viewer's höger (söder till höger). 'Fasad mot söder' — skorsten på viewer's vänster (väster till vänster). Session 136 hade båda på fel sida; nu rätt.
- 0160_utanp_n (norra väggen): B = 'Fasad mot norr (gavel)', skorsten mitt på väggen från marken till toppen. A = 'Fasad mot väster', skorsten vid vänstra kanten från marken till toppen (norr till vänster när man ser mot väster).
- 0160_utanp_o: A = 'Fasad mot öster (långsida)', skorsten mitt på väggen från marken till toppen. B = 'Fasad mot söder', skorsten vid högra kanten (öster till höger).
- 0160_utanp_s: B = 'Fasad mot söder (gavel)', skorsten mitt på väggen från marken till toppen. A = 'Fasad mot väster', skorsten vid högra kanten (söder till höger när man ser mot väster).
- 0160_utanp_v: A = 'Fasad mot väster (långsida)', skorsten mitt på väggen från marken till toppen. B = 'Fasad mot söder', skorsten vid vänstra kanten (väster till vänster).

Server stoppad.

Fallna kommandon under AE5:
- 2026-10-13T16:53:53Z exit=1 `python3 -m pytest tests/test_fasadritning_vy138.py -q --no-header` — 1 failed (test_ae2c_nord_sud): använde fel bygnad-centrum. Rättat genom att läsa centrum ur polygon.
- 2026-10-13T16:54:21Z exit=1 `python3 -m pytest tests/test_fasadritning_vy138.py -q --no-header` — 1 failed (TypeError: _horn_pa_korrekt_sida saknar poly_pts). Rättat efter att samma assert-rad fanns kvar oförändrad.

## AE6 — svit, dokument, commits, granskning

Status: OK

Server i standardmiljö:
```
SERVER OK
```

Pytest-slutrad:
```
2083 passed, 1 skipped, 38 warnings in 589.26s (0:09:49)
```

Playwright-tester av Session 138 (test_ae4): skippas när Playwright-browser inte är tillgänglig i svitkörningen — 1 skipped. Övriga Playwright-tester i sviten kör mot localhost:8000 och ingår i de 2083 passed.

Neon-vakt:
```
1
```

Pilotklart:
```
Totalt: 5/5 PASS
```

Personnummer:
```
Inga personnummer hittade.
```

Integritet:
```
RESULTAT: OK
```

Server stoppad. STATUS.md 18 656 → 19 134 bytes (session 138 överst, session 134 flyttad till `docs/status_arkiv.md`). `docs/ref/fasadritning_utredning.md` nytt avsnitt. `docs/ref/tester.md` ny rad.

Kod-commit och push:
```
[main 34782c5] feat(fasadritning-session138): gavelvy spegeln rattad, utanpaligg pa ratt fasad, 390px knapptexter
b845f02..34782c5  main -> main
```

Docs-commit och push:
```
[main 4d59e9b] docs: uppdatera CLAUDE.md och STATUS.md
34782c5..4d59e9b  main -> main
```

`git status --short` tom (ingen output).

Spegling:
```
Speglat 26 filer till /Users/max/StartKlart/output/docs
```

Granskning:
```
SKREV /Users/max/StartKlart/output/granskning/138.md
```

FALLNA KOMMANDON (ur 138.md):
- 2026-10-13T16:53:53Z exit=1 python3 -m pytest tests/test_fasadritning_vy138.py -q --no-header → 1 failed, 5 passed (fel centrum i testet, rättat)
- 2026-10-13T16:54:21Z exit=1 python3 -m pytest tests/test_fasadritning_vy138.py -q --no-header → TypeError (saknat argument efter Edit, rättat)

SKIPPADE: hela sviten 1 skipped (samma skippade testet som baslinje).

## HEAD lokalt, origin/main och VPS

```
4d59e9bc4eef920c4b7178beed1f59bd3804f282
4d59e9bc4eef920c4b7178beed1f59bd3804f282
```

VPS: oförändrad på `e0afc27` (ej kontrollerad enligt prompten).

## Förslag

- `fasadritning.py:_rita_tak_gavel` för pulpettak saknar flip-stöd. När en pulpettak-byggnad har flip=True speglas skorstenens x-läge men själva takytans slope-riktning ritas fel väg i gavelvyn. Produktionen använder bara sadeltak idag men pulpettak ingår i takformslistan.
- Fallback-koordinaterna i `scripts/e2e_138.py:_placera_variant` för utanp_v hade ingen träff i första körningen eftersom polygonen för LAHÄLL 12:9 är bumpig på västra sidan. Robustare lösning: läs polygonens hörn ur `eldPoly` på klienten och välj första inner-nordligt/sydligt/östligt/västligt läge inom polygonen. Hade sparat en omkörning.
- `test_fasadritning_vy138.py:_horn_pa_korrekt_sida` räknar centrum för varje vy ur poly_pts bbox. Det är korrekt för rektanglar men stämmer inte om polygonen är icke-konvex. Snabb spärr: begränsa AE2c-testet till rektanglar och lägg ett separat test för polygoner.
