---
name: playwright
description: Ladda när sessionen använder Playwright MCP eller Python playwright — origins-listan, BankID-redirect, webbskrapning av tillverkarsidor, kommunala e-tjänster. Innehåller "Starta session med Playwright", origins-regler och webbskrapningsregler ordagrant ur tidigare CLAUDE.md.
---

## Playwright

**Playwright MCP** (`@playwright/mcp`) kör i Claude Code-sessionens tillåtna origins-lista.

**Starta session med Playwright:**
```
cd ~/startklart && pkill -f '@playwright/mcp'; pkill -f '.playwright/profil'; python3 scripts/bygg_playwright_config.py && { claude mcp remove playwright 2>/dev/null; claude mcp add playwright -- npx @playwright/mcp@latest --config config/playwright_mcp.json && claude --dangerously-skip-permissions; }
```
Lägg till --local efter bygg_playwright_config.py för localhost:8000.

**Hanterar origins:**
- Basfil: `config/playwright_origins_bas.txt` — en origin per rad, `#`-kommentarer tillåtna. Ny origin läggs till här (med källa och Maxs OK) — aldrig direkt i `config/playwright_mcp.json`.
- Kommunregister: `config/kommun_register.csv` — verifierade raders domäner inkluderas automatiskt.
- `scripts/bygg_playwright_config.py` läser bas + CSV och skriver `config/playwright_mcp.json`; kör alltid innan ny session.
- Aldrig wildcard-subdomäner i origins-listan.
- **`allowedOrigins` påverkar INTE redirects** (dokumenterat i @playwright/mcp README: *"does not affect redirects"*). Listan styr vilka origins browsern kan hämta resurser från — inte vilka URL:er den kan navigera till via redirect. Konsekvens för BankID: browsern följer redirect till grandid.com oavsett om domänen finns i listan, men utan den kan browsern inte ladda JS/CSS därifrån → sidan renderas ej.

**Python playwright** (`playwright.sync_api.sync_playwright`) används i produktionskod (`startklart/dop/browser.py`). Kräver Google Chrome installerat; starta med `channel='chrome'` på macOS 13 Ventura (Chromium stöds ej av Playwright på mac13). `playwright install chromium` misslyckas på mac13 — använd systembrowsern. Minimum 2 sekunder delay mellan sidanrop.

**Regler för webbskrapning:**
- Kontrollera `robots.txt` per domän; avbryt genast om path är `Disallow`
- Tillåt aldrig navigation till en origin utanför `_TILLVERKARE_PARAMS[tillverkare]['allowed_origins']`
- Fyll aldrig i personuppgifter, klicka aldrig på Skicka/Signera/Bekräfta/Spara utkast/Ladda upp
- **Fastighets- eller adresssökning i kommunala e-tjänster får endast göras med en rad i `config/testfastigheter.csv` för aktuell kommun. Saknas rad: fråga Max. Ny rad läggs till först efter Maxs OK.**
- **Värden i disabled/förifyllda personfält (personnummer, namn) lagras aldrig i selektor-filer, rapporter eller loggar. Spara bara fieldDefId, typ och disabled.**
- Kontrollera att nerladdad fil börjar med `%PDF` innan parsning
- Täck aldrig browser-backend-kod med nätverkstest — mocka `sync_playwright` i tester
