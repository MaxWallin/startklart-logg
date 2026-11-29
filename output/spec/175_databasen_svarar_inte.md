# Session 175 — Utredning: 'Fel: Databasen svarar inte' när kunden trycker Handlingar

Max 2026-10-17 ca 14:00 svensk tid (ca 12:00 UTC), iPhone Safari, produktion: efter 'Load failed' (174) fick han nu 'Fel: Databasen svarar inte — försök igen om några sekunder'. Texten kommer från _db_503() i startklart/routes/eldstad.py (HTTP 503) när startklart/db.py kastar DatabaseUnavailable (PoolTimeout efter 8 s + 1,5 s + 8 s, eller psycopg OperationalError). Poolen har max_size=5, min_size=0. Max har godkänt att serverns loggar läses (bara läsning). Ingen kodändring, ingen deploy, inga mejl. Mot Neon bara SELECT.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under DV, DW, DX, exakt de och inga andra.

## DV — serverns loggar (bara läsning)
Kör kommandona under DV i prompten ordagrant, i ordning. Visa rå utdata (maskera allt som liknar token/nyckel/lösenord/anslutningssträng/e-post). Ta fram: varje POST /api/generate/eldstad och /api/actions/resolve sedan 11:30 UTC med status och tid; alla rader med PoolTimeout, DatabaseUnavailable, OperationalError, psycopg, SSL, 503; hur lång tid generate tar och om flera generate-anrop överlappar i tid. Gissa inte orsak utan utdata.
Nyckelord: PoolTimeout.

## DW — kod och Neon
- Läs startklart/db.py och /api/generate/eldstad i startklart/routes/eldstad.py: hur länge hålls en poolanslutning under ett generate-anrop (hela anropet eller bara kort uppslag)? Citera raderna med radnummer. Kan 2–3 samtidiga generate-anrop + fasad_forhandsvisning tömma poolen (max_size=5)?
- Mät från Macen mot Neon (bara SELECT, med produktionens anslutningssträng bara om den finns lokalt i miljön för SELECT, annars hoppa över och skriv det): tid för första anslutning (kall start) och för SELECT 1 tre gånger. Neon kan pausa databasen vid inaktivitet; notera om första anslutningen tar flera sekunder.
- Kör scripts/e2e_prod.py mot produktionssidan (samma --bas som i 171 DM) en gång för 0160 och notera om generate lyckas nu.
Nyckelord: max_size.

## DX — slutsats och avslut
- Sammanställ orsak med belägg ur DV/DW (eller 'orsaken är inte fastställd'), koppla ihop med 174 (Load failed) om utdata stödjer det, och ge 1–3 konkreta rättningsförslag (t.ex. kortare tid med anslutningen, retry i klienten, högre max_size, keepalive mot Neon). Inget implementeras.
- Inga commits behövs utom STATUS.md: kort rad om 175 överst; docs-commit och push. spegla_docs.py.
- granska.py --session 175 sist, rapporten efter. Skriv ordet granska.
