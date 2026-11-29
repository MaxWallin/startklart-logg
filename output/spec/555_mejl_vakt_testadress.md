# Session 555 — Inga riktiga mejl fran tester: testadresser till reserverad doman + vakt i kund_skicka. Max 2026-11-16 12:20 'Godkanns' (B-testadress, B-vakt). Pa main. Ingen deploy.

Underlag: output/korningar/553/rapport.md (Bevis + Forslag). Rapportera under AIC, AID, AIE, exakt de och inga andra. Las om den har filen efter varje kontextsammanfattning.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Inga riktiga mejl: varje lokal server startas med MEJL_TRANSPORT=mock och det visas med ps -E innan nagot mejltest kors.
- Tillatna andringar: startklart/routes/mejl.py, startklart/config/__init__.py (bara MEJL_TRANSPORT-defaulten), testfilerna pa raden 'Tillatna testandringar' i prompten, ny tests/test_mejl_vakt_555.py. data/regler och docs/regler rors inte. Faller ett annat befintligt test: STOPP och redovisa.
- HELA SVITEN KORS INTE.

## AIC — testadresser
Krav output/ko/554 har KLAR eller AVBRUTEN (deployen far inte fa med 555). git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).
grep -rn 'example\.se' tests/ startklart/ scripts/: lista alla traffar. Byt varje mottagaradress i tests/test_mejl_kund_541.py, tests/test_mejl_kund_541_playwright.py, tests/test_mejl_kund_542.py, tests/test_amne_548.py till samma lokal del @example.com (RFC 2606). Traffar i andra filer: lista dem, andra inte, redovisa.
Nyckelord: example.com.

## AID — vakt
1. startklart/config/__init__.py: MEJL_TRANSPORT far ingen tyst default 'rest'; ar variabeln inte satt blir vardet '' (tomt).
2. routes/mejl.py kund_skicka (ca rad 387) och skicka (ca rad 168): ar MEJL_TRANSPORT inte uttryckligen 'rest', 'smtp' eller 'mock' -> 503 med svensk text 'Mejlutskick ar inte konfigurerat' och inget skickas. Befintliga MEJL_AKTIV-kontrollen i skicka behalls.
3. tests/test_mejl_vakt_555.py (TestClient eller monkeypatch, utan natverk): utan MEJL_TRANSPORT -> 503 och transportfunktionen anropas aldrig; 'mock' -> 200 och eml skrivs; 'rest' -> rest-funktionen anropas (mockad, inget natverk).
4. Visa att produktionen inte paverkas: VPS har MEJL_TRANSPORT=rest uttryckligen (552/545-rapporternas mejlkontroll, citera raden). Saknas belagg: STOPP.
Kor tests/test_mejl*.py, tests/test_amne_548.py, tests/test_mejl_vakt_555.py med lokal server KUNDFLODE=1 MEJL_TRANSPORT=mock. 0 failed, inga nya skipped.
Commit + push main. STATUS.md '## Session 555 (2026-11-16) — Mejlvakt + testadresser example.com' overst, under 20000 byte; test_docs_storlek.
Nyckelord: Mejlutskick.

## AIE — avslut
spegla_docs.py. Servern stoppad. granska.py --session 555 --bas <HEAD fran AIC, 40 tecken> sist; rapporten aven till output/korningar/555/rapport.md. Sista raden i rapporten exakt 'SAMLAT: OK' om AIC, AID och AIE ar Status: OK, annars 'SAMLAT: STOPP'. Skriv ordet granska.
Nyckelord: granska.
