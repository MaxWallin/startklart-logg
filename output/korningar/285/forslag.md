**Produktion kräver ingen miljöändring** — spärren är PÅ om `PILOTSPARR` saknas. Första deploy räcker för att stänga sidan. Första pilotkoden (`eldanorrtälje`) läggs in via Max egen körning av `scripts/pilotkod.py lagg-till --kod ... --namn ... --skriv` mot Neon.
**Admin UI** listar bara namn + aktiv + senast + antal — koden kan aldrig läsas tillbaka. Om Max glömmer en kod är enda vägen att lägga till en ny. Övervägs att lägga en liten `skapad`-kolumn om det blir användbart.
**`cf-connecting-ip`** används för rate limiting i produktion. Om CDN byts, överväg att göra `_klient_ip` konfigurerbar (`PILOT_IP_HEADERS=cf-connecting-ip,x-real-ip`).
HEAD lokalt: `2b9a9e9`
origin/main: `2b9a9e9`
VPS: ej kontrollerad
