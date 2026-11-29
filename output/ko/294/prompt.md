Session 294 — Deploy-kontroll (bara läsande): PHP och väntande säkerhetsuppdateringar på VPS:en. Godkänd av Max i chatten 2026-10-27 (se beslutsloggen).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/294_kontroll_vps_php.md (2504 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Mot servern bara de fem kommandona nedan, ordagrant, en gång var. Inget installeras, uppgraderas eller startas om. Ingen kod ändras. Hemligheter skrivs aldrig ut. Använd aldrig ScheduleWakeup eller Monitor. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fel: redovisa, rätta inte. Commit och push av STATUS utan fråga, avsluta utan frågor.

Kommandon mot servern (WO, i ordning):
bash scripts/k.sh ssh root@89.167.47.25 'dpkg -l | grep -i php || echo INGEN_PHP_PA_VARDEN'
bash scripts/k.sh ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web sh -c "command -v php || echo INGEN_PHP_I_CONTAINERN"'
bash scripts/k.sh ssh root@89.167.47.25 'docker ps --format "{{.Image}} {{.Names}} {{.Status}}"'
bash scripts/k.sh ssh root@89.167.47.25 'lsb_release -ds; uname -r; ls /var/run/reboot-required 2>/dev/null || echo INGEN_OMSTART_KRAVS'
bash scripts/k.sh ssh root@89.167.47.25 'apt list --upgradable 2>/dev/null | grep -c -i security; apt list --upgradable 2>/dev/null | head -60'

Beteckningar:
WN — förkontroll
WO — läsande kontroll
WP — avslut

Nyckelord:
WN: BASLINJE
WO: PHP
WP: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/294/rapport.md.
Rapportrad: WN, WO, WP
Sist i rapporten: HEAD lokalt och origin/main; VPS-uppgifterna från WO.
