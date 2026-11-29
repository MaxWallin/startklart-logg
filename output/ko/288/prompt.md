Session 288 — Deploy av data: migration 005_pilotkod i produktionens databas + pilotkoderna eldanorrtälje och e2e (rättning efter deploy 287). Godkänd av Max i chatten 2026-10-26 (se beslutsloggen).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/288_migration_pilotkod_prod.md (3613 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Inga kommandon mot servern. Mot databasen bara kommandona nedan, ordagrant, plus SELECT. Stäng aldrig av TLS-verifiering. Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut (e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt inne i kommandona; filens innehåll visas aldrig). Fel: redovisa, rätta inte. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Kommandon mot produktionens databas (lokalt på Macen):
VR:
bash scripts/k.sh python3 scripts/migrate.py --dry-run
VS (i ordning):
bash scripts/k.sh python3 scripts/migrate.py
bash scripts/k.sh python3 scripts/migrate.py --dry-run
bash scripts/k.sh python3 scripts/pilotkod.py lagg-till --kod eldanorrtälje --namn 'Elda i Norrtälje'
bash scripts/k.sh python3 scripts/pilotkod.py lagg-till --kod eldanorrtälje --namn 'Elda i Norrtälje' --skriv
bash scripts/k.sh bash -c 'python3 scripts/pilotkod.py lagg-till --kod "$(cat lokal_hemligt/pilotkod_e2e.txt)" --namn e2e'
bash scripts/k.sh bash -c 'python3 scripts/pilotkod.py lagg-till --kod "$(cat lokal_hemligt/pilotkod_e2e.txt)" --namn e2e --skriv'
bash scripts/k.sh python3 scripts/pilotkod.py lista

Beteckningar:
VR — förkontroll
VS — migration och koder
VT — kontroll i produktion
VU — avslut

Nyckelord:
VR: BASLINJE
VS: migrations
VT: eldanorrtälje
VU: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/288/rapport.md.
Rapportrad: VR, VS, VT, VU
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
