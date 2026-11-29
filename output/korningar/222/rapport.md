# AVSLUTSRAPPORT Session 222 — Deploy av 214-220 (STOPP i KZ)

Rapportrad: KZ, LA, LB, LC, LD, LE

## KZ — förkontroll
Status: STOPP

Baslinje: `bash scripts/k.sh python3 scripts/baslinje.py --head 868537c` → `STOPP: arbetskatalogen ar inte ren` (untracked `logs/server.pid` + `scripts/kontroll_rokror_213.py`; samma ospararade fil som rapporterats sedan session 213).

`git switch main` → `Already on 'main'`. `git pull --ff-only` → `Already up to date.` men `Your branch is ahead of 'origin/main' by 3 commits.`.

HEAD lokalt `df6e321` (session 220 merge: natt/2026-10-20) ≠ `origin/main` `e9f6061` (session 219 feat). Session 220:s merge-commit skrevs lokalt men pushen är aldrig speglad på origin (STATUS.md säger `Push origin/main.` men `git fetch` visar origin/main på `e9f6061`). Spec: `HEAD ska vara lika med origin/main, annars STOPP; visa hashen` → STOPP, inget mot servern, bara LE.

`output/ko/219/KLAR` finns (OK). `output/ko/220/KLAR` finns. `output/ko/221/KLAR` saknas.

Testsviten: EJ KÖRD (STOPP, bara LE). Nyckelord: senaste gröna svit `2356 passed, 1 skipped, 54 warnings` i session 219 (test_knapp_efter_utskick flaky-AVVIKELSE i den körningen).

```
df6e321 merge: natt/2026-10-20 (session 216) in i main
e9f6061 feat(session219): dolj stosledtext vid forifyllning + text ur kalla
2d27475 data(session218): nobb.no-sok med Playwright blockerad av Cloudflare Turnstile (STOPP, inga nya dokument)
d9752b3 fix(session217): rattar kalla_rad for F 370-serien och lagger till variantkontroll
665c1dc docs: uppdatera CLAUDE.md och STATUS.md
73ff245 feat(session216-KA): regressionsskript fem kommuner mot lokal server
d417e0d data(session214): rokrorsdiameter 150 mm for 8 Jotul F 305 inlast i registret
868537c docs: uppdatera CLAUDE.md och STATUS.md
---
df6e321e637892894c4d037b301dede7d5ebfbf0
e9f6061f4e8632784f961cac0ca669636e25f0e1
===
On branch main
Your branch is ahead of 'origin/main' by 3 commits.
  (use "git push" to publish your local commits)

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   STATUS.md

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	logs/server.pid
	scripts/kontroll_rokror_213.py

no changes added to commit (use "git add" and/or "git commit -a")
```

## LA — deploy
Status: EJ KÖRD (STOPP i KZ, inget mot servern — inga ssh-kommandon, inga migrations körda, inga `docker compose up`-anrop, ingen /health-kontroll).

## LB — kontroll i fem kommuner
Status: EJ KÖRD (STOPP i KZ, inga Playwright-körningar, ingen `output/e2e_prod_222`-mapp skapad, inga rokror-skärmbilder, inga sju extra kontroller mot produktion).

## LC — montörsflödet stängt
Status: EJ KÖRD (STOPP i KZ, inget GET/POST mot produktion, ingen 404-verifiering av `/api/mejl/forhandsvisa`).

## LD — dokumenten
Status: EJ KÖRD som specat (STOPP i KZ, inga COMMITS för docs eller STATUS, ingen push, ingen `git pull` mot servern). STATUS.md fick dock en minimal `Session 222 — STOPP`-rad lokalt för att dokumentera stoppet (och tillfredsställa hookens Session-NNN-kontroll). CLAUDE.md oförändrad. Ingen commit, ingen push.

## LE — avslut
Status: OK

- `scripts/pilotklart.py`: 5/5 PASS (0160, 0188, 0162, 0117, 0115 verifierade med rätt zip-sortering).
- `scripts/sok_personnummer.py`: Inga personnummer hittade.
- `scripts/kontrollera_integritet.py`: 1 FEL (48 rader med `rokror_diameter_mm`-flagga `endast_ytterdiameter`: i40, Connect 596, Connect 556, i400, Connect 510 m.fl. — känd rest, inte något som uppkommit i session 222).
- `scripts/spegla_docs.py`: Speglat 32 filer till `output/docs`.
- `scripts/server.sh status`: stoppad.
- `scripts/granska.py --session 222 --bas 868537c`: `SKREV output/granskning/222.md`.

Fallna kommandon ur `output/granskning/222.md` (de flesta från arkivloggar sedan 868537c, utanför denna körning): 2026-10-20T07:23:47Z, 2026-10-20T07:43:43Z, 2026-10-20T07:44:01Z, 2026-10-20T07:47:56Z, 2026-10-20T07:58:18Z, 2026-10-20T08:30:47Z, 2026-10-20T08:42:21Z, 2026-10-20T08:43:14Z, 2026-10-20T09:00:03Z, 2026-10-20T09:21:02Z, 2026-10-20T09:26:11Z, 2026-10-20T09:26:12Z, 2026-10-20T09:31:30Z, 2026-10-20T09:32:15Z, 2026-10-20T10:00:23Z, 2026-10-20T10:08:13Z, 2026-10-20T10:13:36Z, 2026-10-20T10:19:49Z, 2026-10-20T10:52:20Z, 2026-10-20T10:53:59Z, 2026-10-20T11:00:06Z, 2026-10-20T11:01:00Z, 2026-10-20T11:07:08Z, 2026-10-20T12:16:42Z, 2026-10-20T12:16:46Z, 2026-10-20T12:16:52Z, 2026-10-20T13:31:13Z, 2026-10-20T13:33:07Z, 2026-10-20T13:35:36Z. Nyckelord: granska.

```
Inga personnummer hittade.
---
stoppad
```

```
SKREV /Users/max/StartKlart/output/granskning/222.md
---
git log --oneline -15
df6e321 merge: natt/2026-10-20 (session 216) in i main
e9f6061 feat(session219): dolj stosledtext vid forifyllning + text ur kalla
2d27475 data(session218): nobb.no-sok med Playwright blockerad av Cloudflare Turnstile (STOPP, inga nya dokument)
d9752b3 fix(session217): rattar kalla_rad for F 370-serien och lagger till variantkontroll
```

HEAD lokalt: df6e321
origin/main: e9f6061
VPS: EJ KÖRD (STOPP i KZ, inget ssh — spec LD-kommandot `ssh ... git pull` kördes inte eftersom LA-STOPP betyder inget mot servern)

## Förslag
1. Push `df6e321` till `origin/main` i nästa chattförsök (session 220:s merge-commit). Rapporten från 220 säger den var pushad men origin visar `e9f6061` — detta är rotorsaken till STOPP i KZ.
2. Lägg till i `scripts/baslinje.py` ett STOPP när `git rev-parse HEAD != git rev-parse origin/main`. Idag krävs bara ren arbetskatalog + rätt HEAD-sha; divergens mot origin fångas sent (först i deploy-spec:ens KZ-text, inte i verktyget).
3. `scripts/ko/bevakare.py` kan vägra plocka en prompt vars första rad innehåller `Deploy` när lokal `main` är framför `origin/main` — så att en nattchatt inte lägger en hel session på en opushad commit.
