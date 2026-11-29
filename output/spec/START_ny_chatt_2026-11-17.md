StartKlart — startfil för ny chatt (skriven 2026-11-17 ca 21:20 av Claude, dagchatten 2026-11-17; ersätter START_ny_chatt_2026-11-16.md)

DU ÄR
Som i START_ny_chatt_2026-11-16.md (roll, regler, FÖRST I VARJE NY CHATT, LÄRDOMAR gäller oförändrat). Max 2026-11-15: spara tokens.

NATTEN (före dagchatten 2026-11-17)
- Ingen nattsession. Morgonkörningen startade först 20:22 (schemat försenat).

MINA BESLUT 2026-11-17 (alla i beslutsloggen med 'Ångras')
- Max ~20:30: 'gör taket på fasadritningen snyggare, lite mörkare, spara till nästa deploy' -> 556 KLAR main 3257f33 (grå #8c8c8c, pannrader 0,30 m på långsidan, vit bakgrund på lutningstext; test_tak_fyllning_556). Granskad, godkänd med anmärkning. Ångras: git revert 3257f33.

LÄGE 2026-11-17 21:20
- Produktion: f464df3 (VPS b2d882a). main: 3257f33 (555 + 556 odeployade). Kön: tom.
- Nästa nummer: 557. Nästa beteckning: AII.

OBESVARADE FRÅGOR TILL MAX (morgonbrevet 2026-11-17)
1. Dagens prio: a) OUTPUT_DIR + Neon-tidsgräns, sedan samlad deploy b) regelexpert-rester c) fasadtest i prod på iPhone
2. B-OUTPUT_DIR (output + mock-mejl i samma mapp) + DB_POOL_TIMEOUT 30 s
3. B-samlad deploy 555+556(+ev. OUTPUT_DIR) när sviten är grön (separat Ja före start)

PIPELINE (öppet, prio)
1. [Max] Skicka 5 introduktionsmejl.
2. [Claude, deploy = Max] Samlad deploy 555 + 556 (+ OUTPUT_DIR om godkänd).
3. [Claude] OUTPUT_DIR två mappar; prod-Neon kallstart DB_POOL_TIMEOUT.
4. [Max, server] Beständig volym för output/ på VPS.
5. [Max] Före utanpåliggande skorsten: detaljplan/kulturvärde (PBL 9:37).
6. [Claude] Regelexpert-rester 535; fasad i prod på iPhone.
7. [Claude, prio 3] Fasad F-02 pulpettak: rubrik ovanför ramen; example.se-rester; död kod; instabila Playwright.
