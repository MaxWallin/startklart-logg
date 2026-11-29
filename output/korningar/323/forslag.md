`scripts/baslinje.py` skulle kunna ge ett tydligare felmeddelande nar man kor fran fel gren innan ihopslagning — t.ex. `STOPP: kor fran gren <HEAD-sha>; vaxla till <--head>-grenen forst`. Nytta: snabbare felsokning morgonen efter natt-korning; risk: ingen (bara feltext).
Automatisk flyttning av aldsta session fran STATUS.md till `docs/status_arkiv.md` nar den fjarde laggs till — ett skript som laser rubriker och flyttar aldsta blocket. Nytta: tar bort manuellt steg som upprepas varje session; risk: fel block flyttas om struktur-regex ar for lost.
`scripts/granska.py` listar fallna kommandon fran alla arkivloggar efter bas-commit — rimligt, men det ar lite forvirrande att se 321/322:s fall under 323. En rubrik `## FALLNA KOMMANDON (sessionsegna)` med dagens filter skulle gora det tydligare. Nytta: enklare granskning av egen session; risk: ingen.
HEAD lokalt: `096f3cace7095de5166d55bae0e0dc2142641abf`
origin/natt/2026-10-29: `d21df4d4ffca02da39c558132fd7358f1017aa1d`
origin/main: `096f3cace7095de5166d55bae0e0dc2142641abf`
VPS: ej kontrollerad.
