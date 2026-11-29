# Session 497 — Avslutsrapport

Spec: `/Users/max/StartKlart/output/spec/497_deploy_492_496b.md` (4145 bytes, OK).

## YU — forkontroll — STOPP (nyckelord: passed)

Forkontroll av ko-status, beslutslogg, git-diff och svit kord. Sviten faller
test_regelgaranti_434 bade i fullt kor och vid omkorning -> STOPP enligt
spec (failed > 0 vid omkorning). Inget mot servern.

Branch och HEAD:
```
main
ce2143b4aec242000a9e25eeb339c9b44626fe25 (lokal = origin/main)
```

Ko-status (filer):
```
output/ko/490d: AVBRUTEN  (commit 55b0830 i git log — OK)
output/ko/490f: AVBRUTEN  (commit ce17db8 i git log — OK)
output/ko/493:  KLAR
output/ko/495:  KLAR
output/ko/496:  KLAR
output/ko/496b: AVBRUTEN  (commit ce2143b i git log — OK)
```

Beslutslogg har raderna '490d granskad', '490f granskad', '493 granskad',
'495 granskad', '496 granskad' och '496b granskad' (rader 266, 267, 270,
275, 276, 277 i output/beslutslogg.md, alla som 'Claude:').

git log --oneline 888befc..HEAD:
```
ce2143b etiketter och not utan linjer genom texten (session 496b)
ab22cc1 samma cc i fasadsteg som i PDF + not for skorsten under nock (session 496)
97a8a9d docs: kartlaggning cc-avstand fasadsteg vs PDF (session 495)
1b24eae docs: klicktest i produktion (session 494)
46a94a3 docs: uppdatera CLAUDE.md och STATUS.md
a72dbe1 docs: klicktest i produktion (session 492)
ce17db8 490f: NVI 3000 T450 + Combi innerdiameter 125 mm, verifierad igen (2 rader)
55b0830 490d: NVI 3000 T450 + Combi till kandidat (2 rader)
```
Varje commit tillhor 490d-496b eller ar 'docs:' — OK.

git diff --stat 888befc..HEAD -- startklart/ static/ data/ scripts/hooks/ migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore:
```
 startklart/generators/fasadritning.py | 105 +++++++++++++++++++++++++++++-----
 startklart/routes/eldstad.py          |  39 ++++++++-----
 2 files changed, 117 insertions(+), 27 deletions(-)
```
migrations/, requirements.txt, docker-compose.yml, Dockerfile, .dockerignore
och data/ tomma — OK.

Svit (bash scripts/svit.sh 497), slutraderna:
```
1 failed, 3668 passed, 9 skipped, 51 warnings in 1385.94s (0:23:05)
FAS A RESULTAT: passed=3668 failed=1 errors=0 skipped=9
16 passed in 59.84s
FAS B1 RESULTAT: passed=16 failed=0 errors=0 skipped=0
2 passed in 8.95s
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=18 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=3686 failed=1 errors=0 skipped=9
SVIT STOPP: skipped=9 failed=1 errors=0
```
passed 3686 >= 3654 (OK), errors 0 (OK), skipped 9 <= 10 (OK), failed = 1.

-rs-rader (skippade):
```
SKIPPED [4] tests/test_pdf_layout_370.py:255: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
```

Fallen test: `tests/test_regelgaranti_434.py::test_sparr1_inga_okanda_regelforekomster`.
Orsak: nya 'nvi 3000'-forekomster i startklart/generators/fasadritning.py:360
och :707 saknas i data/regler/_sparrar/kanda_forekomster.json. Tillkomna i
session 496/496b (nya textmallar for not + wrap).

Omkorning (server start KUNDFLODE=1 -> pytest -q -rs -p no:xdist):
```
F.........                                                               [100%]
1 failed, 9 passed in 0.70s
```
Falen igen -> STOPP per spec. Inget mer mot servern.

Jamfort med spec: forvantat passed >= 3654 — fick 3686 (OK). Forvantat
failed = 0 (efter omkorning) — fick 1 (STOPP).

Status: STOPP (test_regelgaranti_434 faller vid omkorning).

## YV — deploy — EJ KORD (nyckelord: migrations)

EJ KORD. YU slutade i STOPP; inga ssh-kommandon mot servern.

Status: EJ KORD.

## YW — kontroll efter deploy — EJ KORD (nyckelord: e2e_prod_497)

EJ KORD. Ingen deploy skedde; ingen e2e kord mot produktionen.

Status: EJ KORD.

## YX — dokumenten — EJ KORD (nyckelord: COMMITS)

EJ KORD. STATUS.md och CLAUDE.md oandrade; ingen docs-commit i denna
session (inget nytt for produktion att dokumentera).

Status: EJ KORD.

## YY — avslut — OK (nyckelord: granska)

pilotklart.py:
```
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf
```

sok_personnummer.py:
```
Inga personnummer hittade.
```

kontrollera_integritet.py (sista raderna):
```
FEL: 6 kandidat-rader borde vara verifierad (kor omvardera_status.py): ['PERMETER SMOOTH AIR 180', 'PERMETER SMOOTH AIR 120', 'PERMETER SMOOTH AIR 130', 'PERMETER SMOOTH AIR 150', 'PERMETER SMOOTH AIR 160']
FEL: 2 rader: parserns nummer skiljer sig (tappat format)
     NVI NVI 3000 T450 reg='DOPSE-T450-CPR-265403' parser=None
     NVI NVI 3000 T450 Combi reg='DOPSE-T450-CPR-265403' parser=None
VARNING: 7 rader har registret ett varde utan giltigt format (Permeter 25)
RESULTAT: 2 FEL
```
Kanda rester fran 490f, ingen nyhet.

spegla_docs.py:
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

git_log.txt forsta raden:
```
ce2143b etiketter och not utan linjer genom texten (session 496b)
```

server.sh status:
```
stoppad
```

granska.py --session 497 --bas 888befc:
```
SKREV /Users/max/StartKlart/output/granskning/497.md
```

Status: OK.

## Forslag

1. En ny session (497b) som lagger 'nvi 3000'-forekomsterna i
   `data/regler/_sparrar/_kanda_forekomster.json` (startklart/generators/fasadritning.py:360
   och :707) enligt regelgaranti-reglerna (434). Dar efter: ny svit och ny deploy.
   Specen for 497b kan omarbetas fran 497 (bas fortfarande 888befc; nya commit
   kan slas ihop med 496b i same spec om Max vill). Forvantad extra tid: ca 30 min.
2. Fallet skulle ha fangats redan av regelexpert-granskningen i session 496 —
   forslag att inkludera 'test_regelgaranti_434 ar gron lokalt innan commit' som
   explicit krav i spec-mallen for alla sessioner som rorer regel-namn i strangar.
3. Deploy-fonster: Max 'godkanner deploy i forvag' (16:00 2026-11-11) kvarstar
   till 497b om Max inte vill omprova. Regeln 'YV far bara borja 07:00-22:30
   svensk tid' galler.

## HEAD

- HEAD lokalt: ce2143b4aec242000a9e25eeb339c9b44626fe25
- origin/main : ce2143b4aec242000a9e25eeb339c9b44626fe25
- VPS        : EJ KORD (ingen git pull mot servern i denna session)
