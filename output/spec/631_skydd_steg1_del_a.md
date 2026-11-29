# 631 - Steg 1 kopieringsskydd del A: pilotsparr pa oppna routes, sparlogg per generering, kod-id i PDF

Bakgrund: Max 2026-11-25 prio 1. Kartlaggning output/korningar/630/rapport.md (las AXN.1, AXN.3, AXN.5). Gren main, HEAD 34fc6fa. Ingen deploy (Max godkanner senare). Inget beteende andras nar PILOTSPARR ar av eller ingen pilotkod-cookie finns (baslinjer och PDF-jamforelser ska vara oforandrade).

## AXQ - pilotsparr
server.py:77-91 sparrar bara /api/. Oppet utan pilotkod i dag: POST /fastighet/search, GET /ortofoto (Lantmateriets nyckel, var kostnad), POST /validate, POST /generate, POST /submit/prepare.
1. Utoka sparren sa att dessa fem sokvagar kraver giltig sk_pilot-cookie nar PILOTSPARR=1 (samma 401-svar som /api/). /, /villkor, /integritet, /health, /static, /api/pilot/*, /h/* forblir oppna.
2. Kontrollera i static/js (map.js, eldstad.js, attefall.js) att anropen sker efter pilotinloggning; redovisa fil:rad. Anropas nagon fore inloggningen: STOPP for AXQ, redovisa.

## AXR - sparlogg per generering
Ny modul startklart/skydd/spar.py + __init__.py (ren ASCII):
- klient_ip(request): cf-connecting-ip, annars forsta x-forwarded-for, annars request.client.host (samma ordning som pilotkod.py:28-32; ateranvand om mojligt).
- pilotkod_id(request): ur sk_pilot via pilotkod_store (som cookie_giltig), None om saknas.
- h(v): sha256(SPAR_SALT + str(v))[:10]; SPAR_SALT ur os.environ, saknas: 'osaltad' och en varning i loggen en gang. Las aldrig .env, skriv aldrig saltvardet.
- logga(request, typ, kommun): _log.info('[spar] typ=%s kommun=%s ip=%s kod=%s', ...). Aldrig klartext-IP eller klartext-kod.
Anropa logga() i borjan av: eldstad.py:539 (typ=eldstad, kommun_kod ur payload), rivning.py:74, solceller.py:38, slutbesked.py:47, mejl.py:168 och mejl.py:377 (typ=mejl/mejl_kund). Fel i logga() far aldrig stoppa genereringen (try/except utan kommentar, _log.warning).

## AXS - kod-id i PDF
- spar.kod_id(request): None utan pilotkod, annars 'sk' + sha256(SPAR_SALT + 'pdf' + str(pilotkod_id))[:12] (deterministiskt per pilotkod, sa vi kan raka fram vilken kod ett lackt PDF kommer fran).
- contextvars.ContextVar AKTUELLT_KOD_ID i spar.py, satts i samma routes som AXR och aterstalls i finally.
- I generatorerna fran AXN.5 (kundguide_layout.py:530-539, kontrollplan_eldstad.py:36-72, situationsplan.py:338-376, planritning_inomhus.py:1409+, etjanst_underlag.py): BARA nar kod-id finns: ReportLab setKeywords/setSubject med kod-id + vit text storlek 1 pa sista sidan; matplotlib metadata Keywords + ax.text vit fontsize 1. Utan kod-id: exakt som i dag.
- Ingen ny beroende-modul, requirements.txt rors inte.

## AXT - prova
Ny testfil tests/test_skydd_631.py (TestClient, monkeypatch av cookie_giltig/pilotkod_id, inga natverksanrop): (1) PILOTSPARR=1 utan cookie: de fem sokvagarna ger 401, /health och / ger 200; (2) logga() skriver [spar] med 10-teckens hash och aldrig klartext-IP (caplog); (3) kod_id None utan cookie och samma varde tva ganger med samma pilotkod; (4) kontrollplan-PDF med kod-id innehaller kod-id i metadata, utan kod-id ar bytes oforandrade mot en korning fore andringen (eller samma sidinnehall om tidsstampel skiljer).
pytest: tests/test_skydd_631.py, tests/test_pilot*.py, tests/test_kommunprofil_571.py, tests/test_kundguide_j2.py, tests/test_kh_kundflode_522.py, tests/test_grundprofil_620.py, tests/test_fastighetsnamn_lm_623.py. Redovisa X passed per fil. HELA SVITEN KORS INTE.

## AXU - avslut
En commit per del (AXQ, AXR, AXS) pa main, push. Rapport enligt CLAUDE.md till output/korningar/631/rapport.md med fillista per commit (git show --stat). Sist: HEAD main, origin/main, git branch --show-current, raden SAMLAT. VPS ej kontrollerad.
