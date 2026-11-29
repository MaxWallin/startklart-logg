# Kort granskning session 440

## COMMITS
c8c0f00 docs: CLAUDE.md under 12 000 byte + skills (session 440)

## FALLNA KOMMANDON
- 2026-11-07T09:26:40Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_claude_md_440.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## QK — baslinje
Status: OK. Nyckelord: BASLINJE.
## QL — införande
Status: OK. Nyckelord: skills.
## QM — prov och avslut
Status: OK. Nyckelord: granska.

## FORSLAG
- Lägg till en liten regression-check i granska.py som flaggar om `.claude/skills/*/SKILL.md` ändras utan `--regelskills-ok`-rad i prompten. Nytta: skyddar skills-innehåll på samma sätt som `data/regler/` skyddas av regelgarantin. Risk: liten, bara ny hookspärr.
- STATUS.md är nu 16 728 byte; tre sessioner (440/442/438) får plats under 20 000 B-gränsen. När nästa session läggs till kommer 438 behöva flyttas till arkivet — överväg en liten `scripts/arkivera_status.py` som automatiserar det. Nytta: minskar risken för glömd arkivering. Risk: tillägg av skript utan användning innan rutinen prövats.
---
HEAD lokalt: c8c0f0076e8741de1795cadf98e9f2b0d3660970
origin/main: c8c0f0076e8741de1795cadf98e9f2b0d3660970
VPS: ej kontrollerad.
