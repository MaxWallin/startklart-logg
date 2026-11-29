# AVSLUTSRAPPORT Session 447 — Backlogstadning

Spec `output/spec/447_backlog_stadning.md` (2519 B). Dagsession pa main, ingen deploy, ingen kodandring. Klassning av 144 oppna backlog-punkter (import `output/os_447/import_backlog.json`, importerad 2026-11-07 12:00 ur `output/natt/backlog.md (Oppna)`).

## RK — baslinje

Status: OK.

```
$ bash scripts/k.sh git switch main
Already on 'main'
$ bash scripts/k.sh git pull --ff-only
Already up to date.
$ bash scripts/k.sh git rev-parse HEAD
6f8db29f9ef8635f01ed411124101ea2e862e587
$ bash scripts/k.sh git rev-parse origin/main
6f8db29f9ef8635f01ed411124101ea2e862e587
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/447_backlog_stadning.md
    2519 /Users/max/StartKlart/output/spec/447_backlog_stadning.md
$ python3 -c "import json; d=json.load(open('output/os_447/import_backlog.json')); print(len(d['arenden']))"
144
```

HEAD lokalt = origin/main = `6f8db29f9ef8635f01ed411124101ea2e862e587`. 144 arenden i importen (kalla `output/natt/backlog.md (Oppna)`, importerad 2026-11-07 12:00). Nyckelord: BASLINJE.

## RL — klassning

Status: OK.

Resultatet skrevs till `output/os_447/stadning.json` (lista av {id, klass, bevis, kort, dubblett_av}) och `output/os_447/stadning.md` (tabell per klass). Nyckelord: stadning.json.

```
$ python3 -c "
import json
from collections import Counter
d = json.load(open('output/os_447/stadning.json'))
print('totalt:', len(d))
print(Counter(r['klass'] for r in d))
print('dubletter:', sum(1 for r in d if r['dubblett_av']))
"
totalt: 144
Counter({'KVAR': 117, 'KLAR': 27})
dubletter: 9
```

Alla klassningar KLAR har bevis: antingen commit-hash som finns i `git log --all`, fil:rad till existerande fil (output/beslutslogg.md, output/arkiv/beslutslogg_2026-10.md, output/arkiv/backlog_klara.md, STATUS.md, docs/status_arkiv.md), eller citerad fras i CLAUDE.md. Ingen punkt klassad som INAKTUELL (inga uttryckliga ersatt-markeringar i de 144 punkterna; dubletter markerade med `dubblett_av` i stallet).

Dubletter (9): SK-B031->SK-B029, SK-B044->SK-B040, SK-B052->SK-B051, SK-B094->SK-B091, SK-B098->SK-B073, SK-B111->SK-B110, SK-B118->SK-B036, SK-B127->SK-B120, SK-B136->SK-B036.

27 KLAR (med bevis): SK-B002, SK-B014, SK-B016, SK-B018, SK-B024, SK-B029, SK-B031, SK-B033, SK-B038, SK-B040, SK-B042, SK-B044, SK-B051, SK-B052, SK-B053, SK-B054, SK-B055, SK-B057, SK-B060, SK-B078, SK-B093, SK-B102, SK-B106, SK-B124, SK-B130, SK-B134, SK-B137.

## RM — prov och avslut

Status: OK.

Prov i `output/os_447/prov.txt`:

```
# Prov session 447

Prov 1 OK: 144 poster i stadning.json
Prov 2 OK: alla id finns i import_backlog.json
Prov 3 OK: alla KLAR/INAKTUELL har bevis pa existerande fil:rad eller commit i git log eller citerad fras i CLAUDE.md

Antal per klass:
  KVAR: 117
  KLAR: 27

Topp 10 viktigaste KVAR (prio 1), totalt 21 prio-1-punkter:
  SK-B005 | Akersberga Vedspisar: murade spisar far sta invid vagg, andra kaminer och rokror 10 cm
  SK-B010 | Testa effektivare utan att ga mot produktion: testmiljo (staging) med egen billig doman/subdoman
  SK-B011 | Oberoende av Macen: kartlagg allt som bara finns/kors pa Macen (kon/launchd, lokal_hemligt, .env, osparade dat
  SK-B012 | StartKlart OS (claude.ai-app, chatt per kategori): steg 1 kunskapsindex docs/os/ (kon) -> steg 2 app v1 -> ste
  SK-B013 | Ny arbetsstruktur steg 3 (filstruktur output/STRATEGI.md, ARBETSSATT.md, spar/*/LAGE.md + inkorg.md, arkiv/) o
  SK-B026 | Matt for sneddragning: fritt avstand skorsten-nockbalk och skorsten-yttervagg, skorstenens ytterdiameter (rita
  SK-B030 | Regelregister + bevakning av regelverk (kalla, version, ikraft, senast kontrollerad; test stoppar deploy; mana
  SK-B043 | Ovriga Contura utan rokrorsdiameter: las stosmattet ur Contuas anvisningar; 150 -> 150 mm (Contura-svaret); an
  SK-B075 | Halvera sviten for att hitta testfilen som slar ut webblasarnas nat (felet maste vara borta fore matningen)
  SK-B077 | Vanliga sessioner: bara berorda tester; hela sviten en gang i deployen. Samlad deploy en gang per dag (ca 17;
```

STATUS.md uppdaterad: 'Senast uppdaterad: 2026-11-07 (session 447)', `## Session 447 (2026-11-07) — Backlogstadning` overst. Storlek 19553 B < 20000 B.

```
$ python3 -m pytest tests/test_docs_storlek.py -q
.....                                                                    [100%]
5 passed in 0.10s
```

Commit:

```
$ bash scripts/k.sh git add STATUS.md
$ bash scripts/k.sh git commit -m "docs: backlogstadning (session 447)"
[main 7df6f96] docs: backlogstadning (session 447)
 1 file changed, 13 insertions(+), 1 deletion(-)
$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   6f8db29..7df6f96  main -> main
```

Spegla docs:

```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Granska:

```
$ bash scripts/k.sh python3 scripts/granska.py --session 447 --bas 6f8db29f9ef8635f01ed411124101ea2e862e587
SKREV /Users/max/StartKlart/output/granskning/447.md
```

Innehall i `output/granskning/447.md` (utdrag): Commits sedan basen = `7df6f96 docs: backlogstadning (session 447)`; diff-stat `STATUS.md | 14 +++++++++++++-`. Inga nya/borttagna filer, inga fallna kommandon, inga produktionskommandon, inga sakerhetsfel. Pytest: `5 passed in 0.10s` (bara test_docs_storlek). Hel svit: INGEN HEL SVIT (specen krav ingen hel svit; forbjuden).

Nyckelord: granska.

## HEAD

HEAD lokalt (efter commit och push) = `7df6f96d271ebe64468e9acdf6e954fa27ff7641`.
origin/main = `7df6f96d271ebe64468e9acdf6e954fa27ff7641`.
VPS: ej kontrollerad (ingen deploy).

## Forslag

- SK-B030 (regelregister + bevakning): 429-434 (regelgaranti) och 442-444 (kunskapsindex + kvalitetspass) tacker delar. Punkten kan omformuleras eller delas i KLAR-del (regelgaranti pa plats) + KVAR-del (manadsbevakning + Boverkets BBR/BFS).
- SK-B018 formulerades som "inforande i ordning: 429 KLAR + 431 KLAR + 432 KLAR -> deploy". Deploy 446 har genomforts (2026-11-07 13:33 CET, commit 8aaf848). Punkten kan flyttas till Klara-arkivet.
- SK-B053, SK-B054, SK-B057, SK-B060 beskriver sessioner som deployats i 373/364/359 — rubrikerna innehaller egna "KLAR" + commit-hash direkt i backlogen, vilket indikerar att de aldrig borde ha kvarstatt som Oppna. Overvag att 'natten' (importmekanismen) automatiskt flyttar backlograder som innehaller "KLAR" + commit till backlog_klara.md.
- De 9 dubletterna (framst SK-B036/B118/B136 nattchatten och SK-B073/B098 BankID-kartlaggning rivning) bor slas ihop vid nasta backlog-redigering.
- SK-B094, SK-B095, SK-B075, SK-B091 (Chrome/svit/webbnat) ar prio 1 och aterkommande — kopplas till 446 RE4 AVVIKELSE (chrome_preflight example.com ger TimeoutError).
