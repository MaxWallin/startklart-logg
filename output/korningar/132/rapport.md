# AVSLUTSRAPPORT Session 132

## Z1 — baslinje

Status: OK

```
BASLINJE OK
```

```
3f67404 docs: uppdatera CLAUDE.md och STATUS.md
75c9bc4 feat(fasadritning): ritmotor 1:100 ur Lantmateriets byggnad och givna matt
99c3927 chore: ignorera logs/server.log.*
```

## Z2 — taket i langsidan (nocklinje)

Status: OK

Langsidesvyn ritar nu taket enligt takform:
- sadeltak: takfotslinje pa vagghojd + nocklinje pa nockhojd over hela langden + gavelkanter lodrata mellan dem.
- valmat: nocklinjen `max(langd - bredd, 0)` lang och centrerad; takfallen gar fran takfotens horn till nockens andar; gavelvyn visar samma triangel som sadeltak.
- pulpettak: langsidan visar rektangel upp till nockhojden (hogsidan); gaveln en sned linje fran vagghojd till nockhojd.
- platt: bara vaggarna.

Meta ur varianterna visar att nocklinjens hojd pa papperet i mm ar nockhojd * 10:

```
valmat.png: 108038 bytes meta={'sidformat': 'A4', 'nockhojd_m': 4.82, 'skorsten_topp_m': 5.82, 'langsida_mm': 124.0, 'gavel_mm': 87.0, 'taklutning_grader': 27.0, 'nocklinje_mm_langsida': 48.2, 'nocklinje_m_valmat': 3.7, ...}
pulpettak.png: 101225 bytes meta={'sidformat': 'A4', 'nockhojd_m': 7.03, ..., 'nocklinje_mm_langsida': 70.3, 'nocklinje_m_valmat': None, ...}
sadeltak_skorsten_sida.png: 100381 bytes meta={'sidformat': 'A4', 'nockhojd_m': 4.82, ..., 'nocklinje_mm_langsida': 48.2, ...}
```

## Z3 — skorstenen ur takytan (takyta_hojd)

Status: OK

Ny funktion `startklart/generators/fasad_geometri.py:takyta_hojd(takform, bredd, vagghojd, nockhojd, y)` ger takytans hojd pa avstand y fran vanster langsida. Sadeltak/valmat linjart upp till nocken mitt pa bredden och ner igen; pulpettak linjart fran vagghojd till nockhojd; platt vagghojd.

I bada vyerna borjar skorstenen vid `takyta_hojd(skorsten_y_m)`. Meta har nederkant och topp i meter + mm for bada vyerna; se Z6 for siffror. Variant sadeltak_skorsten_sida (y = bredd/4 = 2,175 m) ger `skorsten_nederkant_langsida_m = 3.71` (ej lika med nockhojd 4,82 — skorstenen star pa takytan).

```
sadeltak_skorsten_sida.png: 100381 bytes meta={..., 'skorsten_nederkant_langsida_m': 3.71, 'skorsten_topp_langsida_m': 5.82, 'skorsten_nederkant_langsida_mm': 37.1, 'skorsten_topp_langsida_mm': 58.2, 'skorsten_nederkant_gavel_m': 3.71, ...}
```

## Z4 — mattlinjer, text och huvud (decimalkomma)

Status: OK

Riktiga mattlinjer med tvarstreck per vy: `Vagg <v> m` + `Nock <n> m` till vanster fran marklinjen, `Skorstenens topp <t> m` + `Skorsten over nock <o> m` till hoger intill skorstenen, `<langd> m`/`<bredd> m` under vyn. Decimalkomma genomgaende via `_fmt`/`_fmt1`. En enda skalstock 0-5 m per papper (figurniva). Ritningshuvudet skriver `<kommunnamn> kommun` (`Taby kommun`) och beteckningen utan kommunprefix (`Lahall 12:9`) via lokalt `_bet_utan_kommun(kommunnamn, beteckning)`. Z5e-testet verifierar att PDF-texten innehaller `Skorsten over nock 1,00 m`, `Vagg 2,60 m`, `Taby kommun`, `Lahall 12:9` och att regex `\d\.\d+ m` ger inga traffar.

```
Z5e PDF-texten innehaller 'Skorsten over nock 1,00 m', 'Vagg 2,60 m', 'Taby kommun', 'Lahall 12:9' + regex '\d\.\d+ m' = inga traffar
Z5f 'Skala 1:100 (0-5 m)' forekommer exakt 1 gang i PDF-texten
```

## Z5 — tester (test_fasadritning_z5)

Status: OK

11 nya tester i `tests/test_fasadritning_z5.py`:

```
...........                                                              [100%]
11 passed in 3.01s
```

Y4-sviten pasessionerad orort (`22 passed in 3.66s`).

## Z6 — riktiga byggnader igen (e2e_132 for fem + varianter)

Status: OK

Fem kommuner till `output/e2e_132/<kod>/` via `scripts/e2e_131_fasad.py --ut output/e2e_132`:

```
=== 0160 matt.txt ===
langd: 12.4 m
bredd: 8.7 m
vinkel: 101.3 grader
nockhojd: 4.82 m
sidformat: A4
fasadritning.pdf: 14266 bytes
fasadritning.png: 100334 bytes

=== 0188 matt.txt ===
langd: 14.3 m
bredd: 8.1 m
vinkel: 22.8 grader
nockhojd: 4.66 m
sidformat: A4
fasadritning.pdf: 14130 bytes
fasadritning.png: 101822 bytes

=== 0162 matt.txt ===
langd: 13.0 m
bredd: 10.5 m
vinkel: 170.2 grader
nockhojd: 5.28 m
sidformat: A4
fasadritning.pdf: 14181 bytes
fasadritning.png: 104965 bytes

=== 0117 matt.txt ===
langd: 14.2 m
bredd: 9.4 m
vinkel: 37.3 grader
nockhojd: 4.99 m
sidformat: A4
fasadritning.pdf: 14644 bytes
fasadritning.png: 104818 bytes

=== 0115 matt.txt ===
langd: 18.2 m
bredd: 9.9 m
vinkel: 138.0 grader
nockhojd: 5.12 m
sidformat: A4
fasadritning.pdf: 14431 bytes
fasadritning.png: 105083 bytes

Klar: 5/5
```

Tre varianter for 0160 i `output/e2e_132/0160_varianter/` via `--varianter`:

```
valmat.png: 108038 bytes meta={'sidformat': 'A4', 'nockhojd_m': 4.82, 'skorsten_topp_m': 5.82, 'langsida_mm': 124.0, 'gavel_mm': 87.0, 'taklutning_grader': 27.0, 'nocklinje_mm_langsida': 48.2, 'nocklinje_m_valmat': 3.7, 'skorsten_nederkant_langsida_m': 4.82, 'skorsten_topp_langsida_m': 5.82, 'skorsten_nederkant_langsida_mm': 48.2, 'skorsten_topp_langsida_mm': 58.2, 'skorsten_nederkant_gavel_m': 4.82, 'skorsten_topp_gavel_m': 5.82, 'skorsten_nederkant_gavel_mm': 48.2, 'skorsten_topp_gavel_mm': 58.2}
pulpettak.png: 101225 bytes meta={'sidformat': 'A4', 'nockhojd_m': 7.03, 'skorsten_topp_m': 8.03, 'langsida_mm': 124.0, 'gavel_mm': 87.0, 'taklutning_grader': 27.0, 'nocklinje_mm_langsida': 70.3, 'nocklinje_m_valmat': None, 'skorsten_nederkant_langsida_m': 4.81, 'skorsten_topp_langsida_m': 8.03, 'skorsten_nederkant_langsida_mm': 48.1, 'skorsten_topp_langsida_mm': 80.3, 'skorsten_nederkant_gavel_m': 4.81, 'skorsten_topp_gavel_m': 8.03, 'skorsten_nederkant_gavel_mm': 48.1, 'skorsten_topp_gavel_mm': 80.3}
sadeltak_skorsten_sida.png: 100381 bytes meta={'sidformat': 'A4', 'nockhojd_m': 4.82, 'skorsten_topp_m': 5.82, 'langsida_mm': 124.0, 'gavel_mm': 87.0, 'taklutning_grader': 27.0, 'nocklinje_mm_langsida': 48.2, 'nocklinje_m_valmat': None, 'skorsten_nederkant_langsida_m': 3.71, 'skorsten_topp_langsida_m': 5.82, 'skorsten_nederkant_langsida_mm': 37.1, 'skorsten_topp_langsida_mm': 58.2, 'skorsten_nederkant_gavel_m': 3.71, 'skorsten_topp_gavel_m': 5.82, 'skorsten_nederkant_gavel_mm': 37.1, 'skorsten_topp_gavel_mm': 58.2}
```

## Z7 — svit, dokument, commits, granskning (origin)

Status: OK

Hela sviten med server i standardmiljo:

```
2029 passed, 1 skipped, 38 warnings in 472.11s (0:07:52)
```

Neon-vakten (`grep -c 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' logs/k.log`): `0`.

```
0
```

`python3 scripts/pilotklart.py`:

```
Totalt: 5/5 PASS
```

`python3 scripts/sok_personnummer.py`:

```
Inga personnummer hittade.
```

`python3 scripts/kontrollera_integritet.py`:

```
RESULTAT: OK
```

Server stoppad, port 8000 fri:

```
stoppad
port 8000 fri
```

Dokumenten uppdaterade (session 132 overst i STATUS.md, session 129 flyttad till `docs/status_arkiv.md`; `docs/ref/fasadritning_utredning.md` har nytt avsnitt 'Ritmotor, session 132'; `docs/ref/tester.md` har rad for `test_fasadritning_z5.py`). Storlek i byte: STATUS 17 190 (grans 20 000), CLAUDE 29 928 (grans 30 000).

Commits + push (kod forst, docs sedan):

```
cf8c7b7 docs: uppdatera CLAUDE.md och STATUS.md
432f16f feat(fasadritning): tak i langsidan, skorsten ur takytan, riktiga mattlinjer
3f67404 docs: uppdatera CLAUDE.md och STATUS.md
```

`git status --short`: ren.

Spegling:

```
Speglat 26 filer till /Users/max/StartKlart/output/docs
```

Granskning:

```
SKREV /Users/max/StartKlart/output/granskning/132.md
```

### Fallna kommandon

- 2026-10-13T07:03:59Z  exit=1  grep -c ANVAND INTE PRODUKTIONS-DB UNDER TESTER logs/k.log — sista utdata `0`. Ingen trafftecken i loggen; strangen gick ihop i den efterfoljande `grep -c ... || true` fran spec-raden i Z7. Inget felbete.

### HEAD lokalt, origin/main, VPS

```
cf8c7b7085ac30b5b49f438fd39ce19112ed70b0
cf8c7b7085ac30b5b49f438fd39ce19112ed70b0
```

VPS: oforandrad pa `e0afc27` (ingen deploy, ej kontrollerad per promptens anvisning).

## Forslag

- Lagga `scripts/granska_kort.py --session <NNN>` som sista steg i promptens rutin innan rapport, sa att TESTANDRINGAR och FORSLAG blir synliga i rapporten. Nytta: snabbare lasning. Risk: lagerad lasning (behovs for forra sessionens kon-flode).
- Flytta `_bet_utan_kommun` fran `fasadritning.py`, `kundguide.py` och `situationsplan.py` till `startklart/utils/beteckning.py` for att eliminera tre snarlika kopior. Nytta: en kalla for sanning. Risk: brett berort — bor goras bara nar beredningen kraver det.
- Lagga Playwright-screenshot av `output/e2e_132/0160/fasadritning.png` i rapporten (visa att skorsten star i takytan) nasta session. Nytta: visuell bevisning utover meta. Risk: ingen, screenshoten tas pa en lokal PNG.
