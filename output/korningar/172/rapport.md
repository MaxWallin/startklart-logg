# AVSLUTSRAPPORT session 172

## DQ — mobilkontroll mot produktionen

`scripts/e2e_172.py` kor kundfloedet (Taby 0160 LAHALL 12:9, befintlig
skorsten, sadeltak, Testfirma AB) till fasadsteget i viewport 375x812
och 390x844 mot https://startklart.ai. Skriptet vaentar hoegst 20 s pa
att `#eld-fv-img` har `naturalWidth > 0` och raden `#eld-nockhojd-rad`
innehaller en siffra, loggar sekunder, samt kor en 2 s-variant for 375.

`output/e2e_172/resultat.txt`:

```
vp375 nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 2.1
vp390 nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 2.0
vp375_2s nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 2.0
```

`output/e2e_172/konsol.txt`:

```
vp375 console error: Failed to load resource: the server responded with a status of 404 (Not Found)
vp390 console error: Failed to load resource: the server responded with a status of 404 (Not Found)
vp375_2s console error: Failed to load resource: the server responded with a status of 404 (Not Found)
```

Inga HTTP 4xx/5xx mot `/api/eldstad/fasad_forhandsvisning` fangades av
response-lyssnaren; de tre 404 ar generiska browserloggrader utan URL
(favicon-liknande resurs). Preview-svaret kom pa 1,6-1,7 s per viewport.

`output/e2e_172/mobil_375_vantat.png` oppnad med Read: 2-kolumners
takformsgrid (Sadeltak+Pulpettak, Valmat tak+Platt tak) dar hela
takfigurerna ryms i respektive kort, raden `Nockhoejd 4,9 m (beraeknad)`
syns under Vagghoejd/Taklutning, FOERHANDSVISNING-rutan visar
`Uppdaterad 1,7 s` och innehaller fasadritningens langsidevy, gavelvy
och situationsplan.

`output/e2e_172/mobil_390_vantat.png` oppnad med Read: samma struktur
som 375, 2 kolumner, Nockhoejd 4,9 m (beraeknad), forhandsvisning
`Uppdaterad 1,6 s` med samma ritning.

`output/e2e_172/mobil_375_2s.png` oppnad med Read: aven med endast 2 s
vaentan hinner preview-svaret komma — status `Uppdaterad 1,6 s`,
ritningen laddad, Nockhoejd 4,9 m (beraeknad). Dvs session 171:s
mobil-375 utan vaentan maste ha fangats paa <1,6 s innan POST-svaret
från `/api/eldstad/fasad_forhandsvisning` fylde `img.src` — ingen bugg
i produkten, bara ogillad timing.

```
vp375 nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 2.1
vp390 nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 2.0
vp375_2s nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 2.0
```

Nyckelord: naturalWidth (wait_for_function i `_vanta` kraever
`i.naturalWidth > 0` + siffra i `#eld-nockhojd-rad`).

Status: OK

## DR — avslut

`tests/test_takform_mobil.py` kor mot lokal server (start via
`bash scripts/server.sh start`), inga koder i appen aendrade:

```
4 passed in 40.58s
```

Commit + push:

```
d23583d docs: uppdatera CLAUDE.md och STATUS.md
132ff47 test(session172): mobilkontroll mot produktion
```

STATUS.md: ny rad om session 172 oeverst, session 169 flyttad till
`docs/status_arkiv.md`. Docs-commit `d23583d`. `python3 scripts/spegla_docs.py`:

```
Speglat 29 filer till /Users/max/StartKlart/output/docs
```

Server stoppad:

```
stoppad
```

`python3 scripts/granska.py --session 172 --bas 8df323d`:

```
SKREV /Users/max/StartKlart/output/granskning/172.md
```

Fallna kommandon (ur `output/granskning/172.md`):

- 2026-10-17T09:11:25Z — `grep -n ockh startklart/static/index.html`
  (fel sokvaeg under utredning, prov med korrekt path lyckades
  omedelbart efter)
- 2026-10-17T09:14:08Z — forsta `python3 scripts/e2e_172.py --bas
  https://startklart.ai` (canvas-klicket landade utanfor polygon pa
  mobil, skriptet ratta sig sjalv med fallback-koordinater; efter
  fix korde tre efterfoeljande korningar OK)
- 2026-10-17T09:25:48Z — `lsof -i :8000` (exit 1 betyder ingen traeff,
  dvs port 8000 ar fri — bekraftar att servern ar nedstaengd)

Nyckelord: granska.

Status: OK

## Foerslag

- `scripts/e2e_prod.py` kan kompletteras med samma `wait_for_function`
  som `_vanta` i `scripts/e2e_172.py` innan `steg4_png`-skarmbilden
  tas, saa att framtida deploy-kontroller inte faangar fasadbilden
  innan `naturalWidth > 0`. Risk: ingen (bara mer robust bild).
- Granska mobil-flygbilden pa samma vis i varje deploy-kontroll
  (session 171 saerskilt). Nytta: tidig upptaeckt av regressioner i
  mobil-layouten; risk: laegger ca 10 s per kommun i e2e_prod.

---

HEAD lokalt:  d23583d94d1183d34e2d961bc15779316a45f381
origin/main:  d23583d94d1183d34e2d961bc15779316a45f381
VPS:          be9dbb7 (ingen deploy denna session)
