# Kort granskning session 438

## COMMITS
ec48ca6 docs: CLAUDE.md-utkast (session 438)

## FALLNA KOMMANDON
- 2026-11-07T07:59:08Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## QD — baslinje och kartlaggning
Status: OK
## QE — utkast
Status: OK
## QF — prov och avslut
Status: OK

## FORSLAG
- Lagg en ny hook-regel i `scripts/hooks/sparra_kommando.py` som blockerar `python -m pytest tests/` och `scripts/svit.sh` utan filvag — gor Loggkravet onodig som pedagogisk patminnelse i prompten. Nytta: regeln kan inte brytas av misstag. Risk: en legitim batch-korning av hela sviten maste anropas med `--allow-hel-svit` eller genom att lista testerna.
- Lagg en hook-policy "nekat verktyg far inte kringgas via Bash/Python" som tracker denies i transkriptet och spararr fortsatt verktygsanrop pa samma filvag/MCP-metod. Nytta: regeln i specen fangas automatiskt. Risk: kraver konsekvent logg i claude.jsonl.
- Nar `.claude/`-skyddet lyfts for en foljdsession, flytta `output/utkast_438/CLAUDE.md` till rot och `output/utkast_438/skills/*` till `.claude/skills/<namn>/SKILL.md`. Prov med samma python3-skript som i QF innan push. Nytta: byter ut dagens 29 961-byte CLAUDE.md mot 8 496-byte utan att nagon rad tappas.
HEAD lokalt:  ec48ca627496110ebc9e9da6fb54d6810d0e1875
origin/main:  ec48ca627496110ebc9e9da6fb54d6810d0e1875
VPS: ej kontrollerad
