# AVSLUTSRAPPORT — session 438

Rapportrad: QD, QE, QF

## QD — baslinje och kartlaggning

Status: OK

Nyckelord: BASLINJE.

```
$ bash scripts/k.sh git switch main && bash scripts/k.sh git pull --ff-only && bash scripts/k.sh git rev-parse HEAD && bash scripts/k.sh git rev-parse origin/main
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
368fe6f27ac0694ef66ecdbb5286e1d78841c8ea
368fe6f27ac0694ef66ecdbb5286e1d78841c8ea
```

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/438_claude_md_skills_utkast.md
    3596 /Users/max/StartKlart/output/spec/438_claude_md_skills_utkast.md
```

```
$ bash scripts/k.sh wc -l /Users/max/StartKlart/CLAUDE.md && bash scripts/k.sh wc -c /Users/max/StartKlart/CLAUDE.md
     221 /Users/max/StartKlart/CLAUDE.md
   29961 /Users/max/StartKlart/CLAUDE.md
```

Avsnitt i dagens CLAUDE.md:
```
5-14 (10 rader, 635 byte) ## Översikt
15-32 (18 rader, 2362 byte) ## Regler i produkten som inte får brytas
33-45 (13 rader, 1216 byte) ## Kodkonventioner
46-53 (8 rader, 677 byte) ## Dokumentregler
54-66 (13 rader, 676 byte) ## Referensfiler
67-79 (13 rader, 1318 byte) ## Avslutsrapport
80-91 (12 rader, 789 byte) ## Sessionens slut
92-99 (8 rader, 723 byte) ## Proaktiva förbättringar
100-127 (28 rader, 2666 byte) ## Playwright
128-178 (51 rader, 11734 byte) ## Hooks
179-184 (6 rader, 2792 byte) ## Kön
185-188 (4 rader, 335 byte) ## Hemligheter
189-222 (34 rader, 3853 byte) ## Hosting
1-4 (4 rader, 172 byte) [PROLOG]
TOTALT 29961 byte, 222 rader
```

Maskinell lasning av CLAUDE.md (fil:rad — krav):
- `tests/test_docs_storlek.py:12` — CLAUDE.md ≤ 30000 byte.
- `tests/test_docs_storlek.py:23` — rubriken `## Referensfiler` + `docs/ref/*.md`-tabellen maste finnas.
- `tests/test_docs_storlek.py:26` — alla `docs/ref/*.md`-pekare i tabellen maste peka pa existerande filer.
- `scripts/hooks/kontrollera_rapport.py:585` — felmeddelandet `Komplettera enligt ## Avslutsrapport i CLAUDE.md.` refererar rubrikens namn.
- `scripts/spegla_docs.py:19`, `tests/test_spegla_docs.py:18` — kopierar CLAUDE.md till `output/docs/`.
- `scripts/gallra_142.py:23` — laser CLAUDE.md som strang for mappskydd.

Rubriker som INTE far flyttas eller byta namn: `## Referensfiler`, `## Avslutsrapport`.

Externa hanvisningar: `docs/ref/ko.md`, `docs/ref/eldstad_mejl.md` m.fl. (via tabellen). Natt-specar och deploy-specar refererar avsnitt i prosa, inte maskinellt.

BASLINJE skrevs till `output/utkast_438/BASLINJE.md` (5232 byte).

## QE — utkast

Status: OK

Nyckelord: SKILL.md.

```
$ bash scripts/k.sh wc -l /Users/max/StartKlart/output/utkast_438/CLAUDE.md && bash scripts/k.sh wc -c /Users/max/StartKlart/output/utkast_438/CLAUDE.md
      99 /Users/max/StartKlart/output/utkast_438/CLAUDE.md
    8496 /Users/max/StartKlart/output/utkast_438/CLAUDE.md
```

Nya CLAUDE.md 99 rader och 8496 byte (forvantat < 200 rader och < 12000 byte — bagge klara).

Skapade filer under `output/utkast_438/`:
- `CLAUDE.md` (99 rader, 8496 byte) — behaller prolog, oversikt, regler i produkten, kodkonventioner, dokumentregler, ## Referensfiler, ## Avslutsrapport, hemligheter, ny ## Produktion (raden `Produktion kor commit 12d20b3 ...`) och ny tabell ## Skills (6 rader).
- `skills/deploy/SKILL.md` — hela ## Hosting ordagrant, frontmatter `name: deploy`.
- `skills/ko-och-specmall/SKILL.md` — hela ## Kon ordagrant.
- `skills/granskning-och-avslut/SKILL.md` — ## Sessionens slut + ## Proaktiva forbattringar ordagrant.
- `skills/playwright/SKILL.md` — hela ## Playwright ordagrant.
- `skills/hooks-referens/SKILL.md` — hela ## Hooks ordagrant.
- `skills/kartlaggning/SKILL.md` — proceduren som anvandes i QD.
- `flytt.tsv` (163 rader, 3167 byte) — radnr<TAB>mal for varje icke-tom rad i dagens CLAUDE.md.
- `hookforslag.md` (2938 byte) — tva nya hook-forslag (pytest tests/ utan filvag; policy vid nekat verktyg) och sju redan hookade regler.

## QF — prov och avslut

Status: OK

Nyckelord: granska.

Prov korde python3 och jamforde nya CLAUDE.md + alla SKILL.md mot dagens CLAUDE.md:
```
# prov.txt — session 438

Nya CLAUDE.md: 99 rader, 8496 byte
Grans: under 200 rader, under 12000 byte
Status: under granserna

Avvikelser (rader i dagens CLAUDE.md som saknas ordagrant i nya CLAUDE.md eller SKILL.md):
  (inga)
Status: 0 avvikelser

Maskinellt lasta avsnitt i nya CLAUDE.md:
  OK: ## Referensfiler
  OK: ## Avslutsrapport
Status: alla kritiska rubriker finns ordagrant
```

STATUS.md: Session 438 overst, Session 433 flyttad till `docs/status_arkiv.md` (overst, fore 432). `Senast uppdaterad: 2026-11-07 (session 438)`.

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/STATUS.md
   17706 /Users/max/StartKlart/STATUS.md
```

Forvantat STATUS.md < 20 000 byte, fick 17 706. OK.

```
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q
.....                                                                    [100%]
5 passed in 0.10s
```

Commit och push:
```
$ bash scripts/k.sh git commit -m "docs: CLAUDE.md-utkast (session 438)"
[main ec48ca6] docs: CLAUDE.md-utkast (session 438)
 2 files changed, 17 insertions(+), 10 deletions(-)

$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   368fe6f..ec48ca6  main -> main
```

Spegling och granskning:
```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs

$ bash scripts/k.sh python3 scripts/granska.py --session 438 --bas 368fe6f27ac0694ef66ecdbb5286e1d78841c8ea
SKREV /Users/max/StartKlart/output/granskning/438.md
```

Fallna kommandon enligt `output/granskning/438.md`:
- 2026-11-07T07:59:08Z exit=1 `lsof -i :8000` — ingen process pa porten efter server stop. Totalt: 1 korning, 1 fallen.

Server stoppad, port 8000 fri:
```
$ bash scripts/k.sh bash scripts/server.sh status && bash scripts/k.sh lsof -i :8000 || echo "port 8000 fri"
stoppad
port 8000 fri
```

## Forslag

- Lagg en ny hook-regel i `scripts/hooks/sparra_kommando.py` som blockerar `python -m pytest tests/` och `scripts/svit.sh` utan filvag — gor Loggkravet onodig som pedagogisk patminnelse i prompten. Nytta: regeln kan inte brytas av misstag. Risk: en legitim batch-korning av hela sviten maste anropas med `--allow-hel-svit` eller genom att lista testerna.
- Lagg en hook-policy "nekat verktyg far inte kringgas via Bash/Python" som tracker denies i transkriptet och spararr fortsatt verktygsanrop pa samma filvag/MCP-metod. Nytta: regeln i specen fangas automatiskt. Risk: kraver konsekvent logg i claude.jsonl.
- Nar `.claude/`-skyddet lyfts for en foljdsession, flytta `output/utkast_438/CLAUDE.md` till rot och `output/utkast_438/skills/*` till `.claude/skills/<namn>/SKILL.md`. Prov med samma python3-skript som i QF innan push. Nytta: byter ut dagens 29 961-byte CLAUDE.md mot 8 496-byte utan att nagon rad tappas.

HEAD lokalt:  ec48ca627496110ebc9e9da6fb54d6810d0e1875
origin/main:  ec48ca627496110ebc9e9da6fb54d6810d0e1875
VPS: ej kontrollerad
