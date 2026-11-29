# Kort granskning session 163

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-16T08:49:37Z exit=2 bash scripts/baslinje.py
- 2026-10-16T08:50:14Z exit=1 ls startklart/db
- 2026-10-16T09:18:26Z exit=1 test -f /tmp/this_file_doesnt_exist
- 2026-10-16T09:18:52Z exit=1 lsof -i :8000
- 2026-10-16T09:19:00Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-16T09:09:30Z  2193 passed, 1 skipped, 54 warnings in 841.46s (0:14:01)
- 2026-10-16T09:13:22Z  2193 passed, 1 skipped, 54 warnings in 841.46s (0:14:01)

## TESTANDRINGAR
- Write tests/test_avstand_yttervagg.py (ny)
- Write tests/test_steg3_nara_yttervagg.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. Lägg till `avstand_bak_brannbart_cm` och `avstand_sida_brannbart_cm`
i produktregistret för Contura i8 och övriga pilotmodeller. Nytta:
varningen slar till pa riktiga placeringar; risk: måste parsas ur
installationsanvisningen manuellt (anvisning.py extraherar inte
dessa idag).
2. Lagg till en orienteringskontroll (riktning='bak'/'sida') i steg 3,
t.ex. "Vilken sida av eldstaden ligger närmast ytterväggen?". Idag
används alltid `max(bak, sida)` som konservativ fallback. Nytta:
mer korrekt varning; risk: fler frågor i kundflödet.
3. Enhetstest för `scripts/granska.py`-rapportens fallna kommandon:
bevis att `logs/STOPP` inte skrivs vid harmlösa exit-1 (lsof utan
match, test -f pa saknad fil). Nytta: hooken rapporterar vad som
är verkligt problem; risk: inga.
