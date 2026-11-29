Session 175 — Deploy-kontroll utan deploy: läser serverloggar och utreder 'Databasen svarar inte' på Handlingar i produktionen. Godkänt av Max i chatten 2026-10-17 (läsning av serverloggar). Ingen kodändring, inget ändras på servern.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/175_databasen_svarar_inte.md (2549 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Appens kod och tester ändras inte. Mot servern körs bara kommandona nedan, ordagrant, vid sin beteckning; inget som ändrar något på servern. Mot Neon bara SELECT. Inga mejl, ingen deploy. Hemligheter och anslutningssträngar skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot servern:
DV (i ordning):
ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 60m --timestamps web 2>&1 | grep -E "POST /api/generate/eldstad|POST /api/actions/resolve|POST /api/eldstad/fasad_forhandsvisning" | tail -n 120'
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 60m --timestamps web 2>&1 | grep -i -E "pooltimeout|databaseunavailable|operationalerror|psycopg|ssl|503|traceback|warning|error" | tail -n 200'

Beteckningar:
DV — serverns loggar
DW — kod och Neon
DX — slutsats och avslut

Nyckelord:
DV: PoolTimeout
DW: max_size
DX: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/175/rapport.md.
Rapportrad: DV, DW, DX
Sist i rapporten: HEAD lokalt, origin/main och VPS.
