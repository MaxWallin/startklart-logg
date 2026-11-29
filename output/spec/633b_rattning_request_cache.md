# 633b - Rattning fore ny deploy: Request-parametern fran 631 + cacheversion

Bakgrund: deploy 633 STOPP i svit (output/korningar/633/rapport.md): failed=39, 25 av dem 422 {"loc":["query","request"],"type":"missing"} i mejl/kundflode/slutbesked-vagar; test_cacheversion_519: index.html ?v=20261123 aldre an senaste js-commit. Rotorsak sannolikt 631 AXR/AXS: 'request: Request = None' (eller liknande) som FastAPI tolkar som query-parameter. Gren main, HEAD e87cc3e. Ingen deploy.

## AYK - rotorsak och rattning
1. git show 6685b1a ce13f2d ffc360d -- startklart/routes/: lista varje ny/andrad parameter 'request' (fil:rad, exakt signatur, import av Request i filen).
2. Ratta sa att FastAPI injicerar Request: 'request: Request' (fastapi.Request importerad i filen), utan standardvarde, eller via Depends om routen ocksa anropas direkt fran Python-kod (grep efter direktanrop av funktionen i startklart/ och tests/; dessa anrop far inte brytas - redovisa).
3. static/index.html: hoj cacheversionen ?v=20261123c till 20261125a pa alla stallen (samma strang overallt). Inget annat i static/ andras.

## AYL - prova
pytest seriellt (MEJL_TRANSPORT=mock; kundflodesfiler mot lokal server bash scripts/server.sh start KUNDFLODE=1 som i svit.sh fas B): tests/test_mejl_g4.py tests/test_mejl_d4.py tests/test_kundflode.py tests/test_sparr_saknad_m2m3.py tests/test_mejl_h5.py tests/test_mejl_vakt_555.py tests/test_cacheversion_519.py tests/test_mejl_text_plain.py tests/test_nedladdningslank_194.py tests/test_mejl_kund_541.py tests/test_mejl_kund_542.py tests/test_amne_548.py tests/test_skydd_631.py tests/test_skydd_632.py tests/test_skydd_632b.py tests/test_frontend_kontrakt.py. Mal: 0 failed. Faller nagot av annan orsak an AYK: redovisa felet ordagrant (forsta 3 raderna), ratta INTE tester. Sedan EN gang bash scripts/svit.sh 633b och redovisa SVIT RESULTAT-raden (stoppa aldrig servern medan svit.sh kor).

## AYM - avslut
En commit 'Skydd 633b: Request-injektion + cacheversion' pa main, push. Rapport enligt CLAUDE.md till output/korningar/633b/rapport.md med git show --stat. Sist: HEAD main, origin/main, git branch --show-current, raden SAMLAT. VPS ej kontrollerad.
