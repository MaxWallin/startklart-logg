Lägg till en liten regression-check i granska.py som flaggar om `.claude/skills/*/SKILL.md` ändras utan `--regelskills-ok`-rad i prompten. Nytta: skyddar skills-innehåll på samma sätt som `data/regler/` skyddas av regelgarantin. Risk: liten, bara ny hookspärr.
STATUS.md är nu 16 728 byte; tre sessioner (440/442/438) får plats under 20 000 B-gränsen. När nästa session läggs till kommer 438 behöva flyttas till arkivet — överväg en liten `scripts/arkivera_status.py` som automatiserar det. Nytta: minskar risken för glömd arkivering. Risk: tillägg av skript utan användning innan rutinen prövats.
--
HEAD lokalt: c8c0f0076e8741de1795cadf98e9f2b0d3660970
origin/main: c8c0f0076e8741de1795cadf98e9f2b0d3660970
VPS: ej kontrollerad.
