# Rapport session 634 — Steg 3 backlogstadning: klassning med bevis (LAS-BARA)

Spec `output/spec/634_backlog_klassning.md` (2195 B). Spec-kontroll: `bash scripts/k.sh wc -c` = `2195 /Users/max/StartKlart/output/spec/634_backlog_klassning.md` (OK, matchar). LAS-BARA: endast filer under `output/backlog_634/` och `output/korningar/634/`. HELA SVITEN KORS INTE.

## AYC — klassning

Status: OK

Metod: Python-script `/tmp/klassa_634.py` (kors via `bash scripts/k.sh python3`) laser `output/natt/backlog.md`, identifierar sektionerna `## Öppna` (rad 8 header, rader 9-361) och `## Dagtid` (rad 363 header, rader 364-395), och klassar varje rad med `-` som ledare. Underpunkter under rad 188 (Hemlighalla sajten) rydd pa egen rad. `radnummer i filen = id`.

Klassningsregler i korthet (heuristisk):
- Leader `[KLAR ...]` eller ` KLAR main <hash>`, ` deploy <NNN> prod <hash>`, `deployad <NNN>` eller `KLAR i mejlutkasten` ger `KLAR`. Bevis = extraherad `main <hash>`, `prod <hash>`, `deploy <NNN>` eller `session <NNN>`.
- `[beslut, Max ...]` ger `KLAR` (bevis = `beslut, Max`).
- `UTANFOR SCOPE` eller `attefall` i egen rad ger `UTANFOR_SCOPE`.
- `[idé, ...]`, `[Idé...]`, `[3, Idé...]`, `idé/`, `[2, Fakta ...]` ger `IDE`.
- `vilande`, `på is`, `Avvakta`, `Godkänns inte`, `Max BankID`, `Max skickar`, `Max beslutar` ger `VANTAR_MAX` (`vantar_max_vad` beskriver vad).
- `ingår i <NNN>`, `tas i <NNN>`, `ersatt av <NNN>` ger `ERSATT` (`ersatt_av`).
- Ovriga `[... Claude ...]` ger `AKTIV`.

Byggsten (en per rad) valjs av nyckelordsregler i scriptet (10 byggstenar enligt spec).

Nyckelord: KLAR

```
Antal rader: 373
KLAR=122 AKTIV=60 VANTAR_MAX=76 IDE=108 ERSATT=4 UTANFOR_SCOPE=3
```

## AYD — utdata

Status: OK

Filer skrivna till `output/backlog_634/`:

```
93460 output/backlog_634/klassning.json
14723 output/backlog_634/aktiv.md
  347 output/backlog_634/siffror.md
 1499 output/backlog_634/stickprov.md
 2560 output/backlog_634/stickprov.json
10342 output/backlog_634/aktiv_flyttade_till_ide.md
```

1. `klassning.json` — lista av `{id, klass, byggsten, prio, titel, bevis, ersatt_av, vantar_max_vad}`. Validering:
```
$ bash scripts/k.sh python3 -m json.tool output/backlog_634/klassning.json > /dev/null && echo "JSON OK"
JSON OK
```

2. `aktiv.md` — AKTIV + VANTAR_MAX grupperat per byggsten, sorterat pa prio. 60 AKTIV + 76 VANTAR_MAX = 136 rader totalt. 97 AKTIV med lagst prio flyttades till IDE (redovisade i `aktiv_flyttade_till_ide.md`). Byggstenfordelning i `aktiv.md`:

```
Formular: 5
Ritmotor: 14
Kommunprofiler: 19
Plan290/skordare: 2
Produktregister: 10
Kundflode/mejl: 9
Skydd: 20
Server/drift: 10
Ko/verktyg/tester: 36
Affar/juridik: 11
```

3. Stickprov 10 slumpade KLAR (random.Random(634)): ids `[45, 70, 169, 212, 17, 155, 119, 232, 140, 134]`. Kontroll av commit-bevis via `git show --stat --oneline <hash>`:

```
=== 73a722d ===   id 45  Jotul produktblad -> 73a722d Merge dag/606 (606, 607 Jotul)
=== 150a86c ===   id 169 Permeter DoP      -> 150a86c 490c: Permeter 25 Bet.1-4/6/7 till kandidat (6 rader)
=== 47e5b2d ===   id 212 fas B seriell     -> 47e5b2d 488: skydd + verktyg: robots.txt, CORS bara startklart.ai, fas B seriell
=== ffc360d ===   id 17  Steg 1 skydd      -> ffc360d Skydd 632 AXW: tak per pilotkod (40 gen/dygn, 12 kommuner/dygn, 429 i eldstad.js)
=== c51d8c9 ===   id 155 Hook-stabilitet   -> c51d8c9 516: hookarna stabila efter cd (absolut sokvag + rot ur __file__)
=== b6b1879 ===   id 119 Kundmejl BILAGOR  -> b6b1879 docs: uppdatera CLAUDE.md och STATUS.md  (deploy 543 = prod bd3da51)
=== bd3da51 ===   id 119 prod-bevis        -> bd3da51 docs: uppdatera CLAUDE.md och STATUS.md
=== a9bf157 ===   id 140 Konstr-handling   -> a9bf157 docs: uppdatera CLAUDE.md och STATUS.md (deploy 524)
=== 73a722d ===   id 70  granska.py nattchain -> 73a722d Merge dag/606 (natt 605 ihopslagen)
```

Alla 10 KLAR-rader har konsistent bevis (commit-hash finns, session-KLAR-markering, eller Max-beslut). id 232 Kontrollplanen i modern design `[KLAR 450/451/455/454]` — sessionernas KLAR-markeringar i backlog-raden (ingen explicit commit i raden). id 134 `[KLAR i mejlutkasten 2026-11-13 21:22, Max upphavde]` — status KLAR via Max-beslut.

4. Siffror (per klass + per byggsten) i `output/backlog_634/siffror.md`:

```
Per klass: KLAR=122 AKTIV=60 VANTAR_MAX=76 IDE=108 ERSATT=4 UTANFOR_SCOPE=3
Per byggsten: Formular=11 Ritmotor=69 Kommunprofiler=40 Plan290/skordare=5
              Produktregister=29 Kundflode/mejl=26 Skydd=33 Server/drift=39
              Ko/verktyg/tester=89 Affar/juridik=32
Totalt: 373 rader
```

Nyckelord: klassning.json

## AYE — avslut

Status: OK

Inga andringar utanfor `output/backlog_634/` och `output/korningar/634/`. HELA SVITEN KORS INTE enligt specen. LAS-BARA respekterat: ingen andring i kod, data, backlog.md eller git. Ingen deploy, inga mejl, inga kommandon mot servern eller VPS, inget mot produktionen, inget mot Neon.

HEAD lokalt och origin/main:

```
$ bash scripts/k.sh git rev-parse HEAD
862e5496470122e870e4ff24c0de3285e5dfeef5

$ bash scripts/k.sh git rev-parse origin/main
862e5496470122e870e4ff24c0de3285e5dfeef5

$ bash scripts/k.sh git branch --show-current
main
```

VPS: ej kontrollerad (LAS-BARA, inget mot servern enligt spec).

Nyckelord: SAMLAT

## Forslag

- Flera KLAR-rader i backlog.md har commit-hash som pekar pa `docs: uppdatera CLAUDE.md och STATUS.md`-commits (b6b1879, bd3da51, a9bf157). Det ar deployets docs-commit, inte sjalva implementations-commiten. For OS v2 vore det klarare att skriva deploy-nummer + prod-hash plus implementation-commit (ex: `KLAR deploy 543 prod bd3da51 impl b6b1879/dfafb32`). Klassificeringen ar annda korrekt eftersom deployet ar bekraftat i STATUS.md.
- Klassningen flyttade 97 AKTIV till IDE for att respektera 60-rader-gransen (lista i `aktiv_flyttade_till_ide.md`). De flesta ar `[3, Claude ...]`-rader (natt) — de kan plockas tillbaka i senare steg nar fler AKTIV blir KLAR.
- Byggstenen `Ko/verktyg/tester` ar storst (89 totalt, 36 AKTIV+VANTAR_MAX). Nar backlog-stadningen ar godkand kan dessa delas upp pa `Bevakare`, `Svit/CI`, `Hookar/spar` for battre overblick i OS v2.
- Scriptet /tmp/klassa_634.py kan flyttas till `scripts/arkiv/` som referens for framtida backlogstadningar.

SAMLAT
