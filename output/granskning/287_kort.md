# Kort granskning session 287

## COMMITS
7beda34 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-26T17:30:33Z exit=1 python3 scripts/pilotkod.py lagg-till --kod eldanorrtälje --namn Elda i Norrtälje --skriv
- 2026-10-26T17:30:43Z exit=1 bash -c python3 scripts/pilotkod.py lagg-till --kod \"\$\(cat lokal_hemligt/pilotkod_e2e.txt\)\" --namn e2e --skriv
- 2026-10-26T17:30:47Z exit=1 python3 scripts/pilotkod.py lista
- 2026-10-26T17:37:05Z exit=1 python3 -m scripts.chrome_preflight
- 2026-10-26T17:47:12Z exit=1 python3 output/e2e_prod_287/extra/skarmbilder.py

## SVITEN
- 2026-10-26T17:27:50Z  2708 passed, 5 skipped, 57 warnings in 2145.48s (0:35:45)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## VL — förkontroll
Status: AVVIKELSE (baslinje stoppade; preflighten föll; sviten grön; e2e-filen OK)
## VM — deploy och första koderna
Status: STOPP (migration 005 kordes INTE automatiskt → pilotkoder kunde INTE infogas i Neon)
## VN — kontroll med och utan kod
Status: STOPP (migration saknas → ingen cookie, e2e kan ej köras)
## VO — montörsflödet stängt
Status: AVVIKELSE (ingen e2e-cookie → 404-kontrollen kan ej köras)
## VP — dokumenten
Status: OK (dokumenten uppdaterade; koderna INTE inlagda så pilotkodernas namn redovisas men status markeras AVVIKELSE i STATUS)
## VQ — avslut
Status: OK (fallna kommandon från granskningen redovisas nedan)

## FORSLAG
1. **Kör migration manuellt**: `ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --apply'` — därefter kan pilotkoderna läggas in med `scripts/pilotkod.py --skriv`. Utan den steget är hela pilotkod-middlewaren funktionsodugligt (POST /api/pilot/kod → 500).
2. **Spec-rättning för framtida deploys**: Specmall `docs/ref/ko.md` bör nämna att nya migrationer kräver ett manuellt `migrate.py --apply`-steg i VM-kommandona. Det här är tredje gången spec och CLAUDE.md divergerar (jfr sessionsarkivet) — en teknisk spärr vore att låta `/health`-svarets `migrations:[]`-kontroll stoppa deploy-skriptet.
3. **Chrome preflight utan nätverk**: `scripts.chrome_preflight` tar 30 s × tre varianter × två omgångar och faller silently när example.com inte svarar. Lägg till en snabbare DNS-probe eller en explicit kontroll av `nc -zw2 example.com 443` innan preflight startar — ca 3 min sparas när nätverket är nere.
