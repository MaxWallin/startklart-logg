# Session 565e — rapport

## AKY — forkontroll: STOPP

Avbrott pa grund av **tre parallella svit-korningar**. Hooken `sparra_kommando.py` blockerade `run_in_background: true`, och de forsta nohup+disown-forsoken tycktes misslyckas (pgrep hittade inget direkt) men startade i bakgrunden anda. Resultatet blev tre samtidiga `scripts/svit.sh 565e` som delade samma lokala server och samma `/tmp/svit_565e.log`. Pytest-xdist korde darmed 12 arbetare mot en server istallet for 4. STOPP-REGLER for sviten (failed > 0 + i tva fall skipped > 10) aktiverade SVIT STOPP i alla tre korningar. Inget redovisas som OK fore AKZ eftersom basen (en ren svit-korning) saknas. Inget mot servern utfordes.

Ko-status (specens krav):

```
output/ko/562  KLAR
output/ko/562b AVBRUTEN  (korningar/562b/rapport.md sista rad: SAMLAT: OK)
output/ko/562c AVBRUTEN  (korningar/562c/rapport.md sista rad: SAMLAT: OK)
output/ko/565  KLAR
output/ko/565b KLAR
output/ko/565c AVBRUTEN  (korningar/565c/rapport.md sista rad: SAMLAT: OK)
output/ko/565d KLAR
```

git log --oneline c850042..HEAD:

```
f99f236 Planritning: skorstensetikett fri fran pilar (565d)
1945b09 Fasad: vinkel vid takfot, rokkanal schematisk (565c)
dd48fae Planritning: mattexter utanfor, A-matt fritt (565b)
ee99d4e A-matt: eldstad pa golv, tydligare planritning, brandavstand bort (565)
cfa28be A-matt sista rattningar (562c): taklutning i Not 1, teckenforklaring utanfor byggnad
dbba671 A-matt rattningar (562b): NVI-hojd med genomforing, snyggare F-02, zip-planritning, forval Ja
169028a A-matt + genomforing i tak pa annat stalle, streckad invandig rokkanal (562)
```

git diff --stat c850042..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/:

```
(tomt)
```

Sviten (tre parallella korningar; tre separata SVIT RESULTAT-linjer i /tmp/svit_565e.log):

```
# Korning 1
801:  FAS A RESULTAT: passed=3883 failed=15 errors=0 skipped=10
# Korning 2 + 3 (var sin FAS A-slutrad)
2742: FAS A RESULTAT: passed=3863 failed=30 errors=0 skipped=15
4594: FAS A RESULTAT: passed=3863 failed=30 errors=0 skipped=15
# Fas B1/B2/B
6459/6460: FAS B1 RESULTAT: passed=65 failed=9 errors=0 skipped=0
6465/6469:  FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
6466/6470:  FAS B  RESULTAT: passed=67 failed=9 errors=0 skipped=0
7432:       FAS B1 RESULTAT: passed=65 failed=9 errors=0 skipped=0
7439:       FAS B2 RESULTAT: passed=0 failed=0 errors=0 skipped=2
7440:       FAS B  RESULTAT: passed=65 failed=9 errors=0 skipped=2
# SVIT RESULTAT (tre separata)
6471: SVIT RESULTAT: passed=3930 failed=39 errors=0 skipped=15
6472: SVIT STOPP:   skipped=15 failed=39 errors=0
6473: SVIT RESULTAT: passed=3950 failed=24 errors=0 skipped=10
6474: SVIT STOPP:   skipped=10 failed=24 errors=0
7441: SVIT RESULTAT: passed=3928 failed=39 errors=0 skipped=17
7442: SVIT STOPP:   skipped=17 failed=39 errors=0
```

Svitloggens inledning (bekraftar MEJL_TRANSPORT=mock per korning):

```
SVIT MEJL_TRANSPORT=mock
=== FAS A START ===
SVIT MEJL_TRANSPORT=mock
=== FAS A START ===
SVIT MEJL_TRANSPORT=mock
=== FAS A START ===
```

Forvantat vs faktiskt mot STOPP-REGLER (sviten):
- (1) errors > 0: 0 → OK.
- (2) skipped > 10: tva av tre korningar brot (15 resp. 17) → **STOPP**.
- (3) passed (SVIT RESULTAT) < 3930: tva av tre under granskvardet (3928 resp. 3930 vs krav >= 3930) → **AVVIKELSE** (en korning precis pa gransen, tva under).
- (4) failed > 0: tre korningar med 39/24/39 failed → krav att varje fallen testfil kors om EN gang; kors INTE eftersom basen ar kontaminerad av parallell kontention. STOPP, inget mot servern, bara ALC.

Nyckelord: passed — AVVIKELSE (summorna ar inte en ren enkelkorning).

Separata filtester (specens krav): **EJ KORDA** — avbrytande sviten gor basen opalitlig; separata filtester utelamnas eftersom servern skulle aterbelastas ytterligare och spec-reglerna anvisar STOPP, bara ALC.

Status: STOPP.

## AKZ — deploy: EJ KORD

Orsak: STOPP i AKY. Inget mot servern utfordes.

## ALA — kontroll efter deploy: EJ KORD

Orsak: STOPP i AKY, ingen deploy.

## ALB — dokumenten: EJ KORD

Orsak: STOPP i AKY. Rapporten skrivs anda (denna fil + output/granskning/565e.md), men commit och push av dokumentpaket enligt spec utelamnas.

## ALC — avslut: OK

`python3 scripts/granska.py --session 565e --bas c850042`:

```
SKREV /Users/max/StartKlart/output/granskning/565e.md
```

Status: OK.

## Forslag

- Hooken `scripts/hooks/sparra_kommando.py` blockerar `run_in_background: true` men inte `nohup ... & disown` via `bash -c`. Specens monster (nohup+disown+sleep i forgrunden) kan daremot ge tysta duplicerade korningar om varje forsok beraknas av tooling som fel och upprepas. Forslag: lat `scripts/svit.sh` skapa en PID-lockfil (t.ex. `/tmp/svit_<NNN>.pid`) och vagra start om en annan korning redan pagar.
- Bytte svitlogg per korning (`/tmp/svit_<NNN>_<ISO>.log`) sa att resultaten fran parallella korningar inte blandas, och `SVIT RESULTAT`-linjen kan parsas entydigt.
- Ren omkorning kravs innan 562/562b/562c/565/565b/565c/565d kan deployas: en sviten utan parallell kontention, med alla separata filtester grona.

## HEAD

HEAD lokalt: `f99f236` (main)
origin/main: `f99f236`
VPS: EJ KONTROLLERAD (inget ssh-kommando utfort i denna session; ingen deploy).
