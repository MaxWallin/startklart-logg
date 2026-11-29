# 630 - Steg 1 kopieringsskydd: kartlaggning och atgardsforslag (LAS-BARA)

Bakgrund: Max 2026-11-25: kopieringsskydd ar prio 1 i dag. Plan v2 steg 1 (output/spec/plan_skydd_moln_arbetssatt.md). Tidigare utredning: output/korningar/479/rapport.md (privat repo, CORS '*', ingen rate limit utom pilotkod-inloggning, eldstad.js 159 kB med tung logik oppen). Hot: en pilotfirma kopierar regler, kommundata eller ritmotor. Ingen kodandring i denna session.

## AXN - vad lamnas ut i dag
1. Lista alla routes (startklart/routes/, server.py) med metod, sokvag, kravs pilotkod-cookie ja/nej, vad svaret innehaller (falt). Sarskilt /api/actions/kommunkrav/{kod}: hela profilen eller urval? Kan alla 290/_grund hamtas i en slinga?
2. static/: vilka filer serveras utan pilotkod (eldstad.js storlek, regeltexter, K-texter, kommunlistor, produktregister). Lista funktioner i eldstad.js som innehaller regellogik (skorstenshojd, avstand, fasadkrav) med radnummer.
3. Rate limit och tak: vad finns per pilotkod/IP (fil:rad). Hur identifieras pilotkoden i en request (cookie, fil:rad).
4. Loggning: vad loggas per generate i dag; varifran kan klientens IP lasas bakom nginx (X-Forwarded-For/X-Real-IP i nginx-konfig i repot, fil:rad; finns den inte i repot: skriv det).
5. PDF-generering: var kan ett osynligt kod-id (hash av pilotkod + tid) laggas i alla PDF:er (metadata + vit 1-pt text) - fil:rad per generator.

## AXO - forslag
Tabell: atgard | fil:rad | storlek (S/M/L) | risk for befintliga tester | kraver deploy. Atgarder minst: (a) kommunkrav bara falten formularet anvander for vald kommun, kraver pilotkod; (b) logg per generate: sha256(IP+salt)[:10], sha256(pilotkod+salt)[:10], kommun, tid; salt ur miljovariabel (las inte vardet); (c) tak per pilotkod och dygn (antal generate + antal olika kommuner), 429 over tak, siffror som konstanter; (d) kod-id i PDF-metadata + osynlig text; (e) regellogik fran eldstad.js till servern - dela upp i delsteg; (f) CORS till startklart.ai; (g) minifiering av JS. Foresla ordning for implementering i tva-tre sessioner med testlista per session.

## AXP - avslut
Inga andringar i kod eller data. HELA SVITEN KORS INTE. Rapport enligt CLAUDE.md till output/korningar/630/rapport.md. Sist: HEAD main, git status (ren), git branch --show-current, raden SAMLAT. VPS ej kontrollerad.
