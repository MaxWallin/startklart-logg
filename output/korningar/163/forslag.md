Lägg till `avstand_bak_brannbart_cm` och `avstand_sida_brannbart_cm`
i produktregistret för Contura i8 och övriga pilotmodeller. Nytta:
varningen slar till pa riktiga placeringar; risk: måste parsas ur
installationsanvisningen manuellt (anvisning.py extraherar inte
dessa idag).
Lagg till en orienteringskontroll (riktning='bak'/'sida') i steg 3,
t.ex. "Vilken sida av eldstaden ligger närmast ytterväggen?". Idag
används alltid `max(bak, sida)` som konservativ fallback. Nytta:
mer korrekt varning; risk: fler frågor i kundflödet.
Enhetstest för `scripts/granska.py`-rapportens fallna kommandon:
bevis att `logs/STOPP` inte skrivs vid harmlösa exit-1 (lsof utan
match, test -f pa saknad fil). Nytta: hooken rapporterar vad som
är verkligt problem; risk: inga.
