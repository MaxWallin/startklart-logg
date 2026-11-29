Session 185 — Bara heltal i block och enhet, nocklinjen bort, snurrande symbol när handlingarna genereras. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/185_heltal_utan_nocklinje_snurra.md (4448 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Tillatna testandringar: tests/test_steg3_mittlinje_178.py tas bort helt (tests/test_steg3_mittlinje_178.py::test_nocklinje_ritas_langs_langsta_axeln, tests/test_steg3_mittlinje_178.py::test_hint_syns_nara_och_doljs_langt_ifran, tests/test_steg3_mittlinje_178.py::test_pulpettak_ritar_ingen_linje, tests/test_steg3_mittlinje_178.py::test_skarmbild_steg3_mittlinje). Godkant av Max i chatten 2026-10-18 (nocklinjen tas bort). Inga andra tester.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Montörsflödet oförändrat utöver FP. kundguide_layout.py, data/byggr/*.json och de genererade PDF-handlingarna ändras inte. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
FM — baslinje
FN — bara heltal i block och enhet
FO — nocklinjen bort
FP — snurrande symbol vid Handlingar
FQ — svit och avslut

Nyckelord:
FM: BASLINJE
FN: inputmode='numeric'
FO: eldNockLinje
FP: spinner
FQ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/185/rapport.md.
Rapportrad: FM, FN, FO, FP, FQ
Sist i rapporten: HEAD lokalt, origin/main och VPS.
