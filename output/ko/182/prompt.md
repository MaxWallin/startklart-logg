Session 182 — Slutför 180 (bara pilotkommunerna i eldstadsflödet) med två godkända teständringar. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/182_slutfor_pilotkommuner.md (2230 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Tillatna testandringar: tests/test_etjanst.py::test_okand_kommun_inga_falt_id_http_200 (200 -> 422 med pilottexten) och tests/test_e2e_prod_kommun.py::test_alla_fem_koderna_gar_att_valja (vantevillkor > 10 -> >= 6). Godkant av Max i chatten 2026-10-17. Inga andra tester.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Montörsflödet och övriga kommunlistor oförändrade. kundguide_layout.py och data/byggr/*.json ändras inte. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
FB — läget
FC — de två testerna och svit
FD — avslut

Nyckelord:
FB: 5aa247c
FC: Tillatna testandringar
FD: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/182/rapport.md.
Rapportrad: FB, FC, FD
Sist i rapporten: HEAD lokalt, origin/main och VPS.
