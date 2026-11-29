# AVSLUTSRAPPORT — Session 440

## QK — baslinje

Status: OK. Nyckelord: BASLINJE.

```
$ bash scripts/k.sh git switch main
Already on 'main'
Your branch is up to date with 'origin/main'.
$ bash scripts/k.sh git pull --ff-only
Already up to date.
$ bash scripts/k.sh git rev-parse HEAD
b6bd95e130c113567fa5378b1fc7ee6a68197ee7
$ bash scripts/k.sh git rev-parse origin/main
b6bd95e130c113567fa5378b1fc7ee6a68197ee7
$ bash scripts/k.sh git status --porcelain
(tomt)
```

```
$ bash scripts/k.sh cp -R output/utkast_438/skills .claude/skills
$ bash scripts/k.sh git status --porcelain
?? .claude/skills/
```

```
$ bash scripts/k.sh bash -c 'for d in deploy granskning-och-avslut hooks-referens kartlaggning ko-och-specmall playwright; do cmp .claude/skills/$d/SKILL.md output/utkast_438/skills/$d/SKILL.md && echo "$d OK"; done'
deploy OK
granskning-och-avslut OK
hooks-referens OK
kartlaggning OK
ko-och-specmall OK
playwright OK
```

BASLINJE skriven. HEAD lokalt och origin/main lika: `b6bd95e130c113567fa5378b1fc7ee6a68197ee7` (40 tecken). Enda osparade posten: `?? .claude/skills/`.

## QL — införande

Status: OK. Nyckelord: skills.

CLAUDE.md ersatt med `output/utkast_438/CLAUDE.md` via Read + Write. Två ändringar:
- Ny rad under `## Regler i produkten som inte får brytas`: `Nekas ett verktyg: gå aldrig runt det via bash eller python — STOPP och redovisa (Max 2026-11-07).`
- Raden under `## Avslutsrapport` bytt från `Se hooks-avsnittet` till `Se skillen hooks-referens`.

```
$ bash scripts/k.sh wc -c -l /Users/max/StartKlart/CLAUDE.md
     100    8607 /Users/max/StartKlart/CLAUDE.md
```

Prov (varje rad i gamla CLAUDE.md finns ordagrant i nya CLAUDE.md eller någon `.claude/skills/*/SKILL.md`, bara den en modifierade raden får avvika):

```
$ bash scripts/k.sh python3 -c "<prov-skript>"
antal avvikelser: 1
78: '- **Loggkrav / Utloggningskrav:** Aktiveras med `Loggkrav: ja` / `Utloggningskrav: ja` i prompten. Se hooks-avsnittet för kontroll.'
```

Ny `tests/test_claude_md_440.py` med 3 tester: rad- och byte-gräns, kritiska rubriker finns, `## Skills`-tabellen nämner varje mapp och frontmatter är korrekt.

```
$ bash scripts/k.sh python3 -m pytest tests/test_claude_md_440.py -v
tests/test_claude_md_440.py::test_claude_md_under_200_rader_och_12000_byte PASSED [ 33%]
tests/test_claude_md_440.py::test_kritiska_rubriker_finns PASSED         [ 66%]
tests/test_claude_md_440.py::test_skills_tabell_namner_varje_mapp_och_frontmatter_ar_korrekt PASSED [100%]

============================== 3 passed in 0.13s ===============================
```

## QM — prov och avslut

Status: OK. Nyckelord: granska.

```
$ bash scripts/k.sh python3 -m pytest tests/test_claude_md_440.py tests/test_docs_storlek.py tests/test_spegla_docs.py tests/test_hook_rapport.py tests/test_hook_sakerhet_413.py -q
........................................................................ [ 57%]
......................................................                   [100%]
126 passed in 6.66s
```

0 failed, 0 skipped.

```
$ bash scripts/k.sh git commit -m "docs: CLAUDE.md under 12 000 byte + skills (session 440)"
[main c8c0f00] docs: CLAUDE.md under 12 000 byte + skills (session 440)
 10 files changed, 263 insertions(+), 148 deletions(-)
 create mode 100644 .claude/skills/deploy/SKILL.md
 create mode 100644 .claude/skills/granskning-och-avslut/SKILL.md
 create mode 100644 .claude/skills/hooks-referens/SKILL.md
 create mode 100644 .claude/skills/kartlaggning/SKILL.md
 create mode 100644 .claude/skills/ko-och-specmall/SKILL.md
 create mode 100644 .claude/skills/playwright/SKILL.md
 create mode 100644 tests/test_claude_md_440.py
$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   b6bd95e..c8c0f00  main -> main
```

```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
$ bash scripts/k.sh python3 scripts/granska.py --session 440 --bas b6bd95e130c113567fa5378b1fc7ee6a68197ee7
SKREV /Users/max/StartKlart/output/granskning/440.md
```

granska.py skrev `output/granskning/440.md`; FALLNA KOMMANDON: (inga). Rapporten finns även i `output/korningar/440/rapport.md`.

## Förslag

- Lägg till en liten regression-check i granska.py som flaggar om `.claude/skills/*/SKILL.md` ändras utan `--regelskills-ok`-rad i prompten. Nytta: skyddar skills-innehåll på samma sätt som `data/regler/` skyddas av regelgarantin. Risk: liten, bara ny hookspärr.
- STATUS.md är nu 16 728 byte; tre sessioner (440/442/438) får plats under 20 000 B-gränsen. När nästa session läggs till kommer 438 behöva flyttas till arkivet — överväg en liten `scripts/arkivera_status.py` som automatiserar det. Nytta: minskar risken för glömd arkivering. Risk: tillägg av skript utan användning innan rutinen prövats.

---

HEAD lokalt: c8c0f0076e8741de1795cadf98e9f2b0d3660970
origin/main: c8c0f0076e8741de1795cadf98e9f2b0d3660970
VPS: ej kontrollerad.
