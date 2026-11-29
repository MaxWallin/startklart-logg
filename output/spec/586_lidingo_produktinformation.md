# 586 — Lidingo 0186: 'Produktinformation' = tillverkarens produktblad + monteringsanvisning. Main, ingen deploy.

Bakgrund: Max 2026-11-21 08:25: i Lidingos e-tjanst (falt 'Produktinformation', valfritt) ska StartKlart lagga tillverkarens produktblad och monteringsanvisning for eldstad och skorsten - inte konstruktionshandlingen. I dag: startklart/data/kommuner/0186.json eldstad.bilagor.falt id 'produktinformation' dokument ['konstruktionshandling'].

## AQC — kartlaggning
- git status, git log --oneline -3 (main f90089d eller senare).
- Finns produktblad och/eller monteringsanvisning i produktregistret (001_produktregister.sql, tabeller/kolumner, admin_dop.js, data/dop/ eller motsvarande)? Redovisa fil:rad, kolumnnamn, hur manga eldstads- och skorstensmodeller som har respektive dokument (SELECT mot Neon, bara SELECT). Hur hamtas DoP i dag till zip (dop_eldstad/dop_skorsten) - fil:rad.
- Redovisa vilka dokumentnycklar profilformatet stodjer (startklart/kommuner/profil.py) och hur 'konstruktionshandling' anvands i andra profiler.

## AQD — andring (bara om dokumenten finns i registret for minst en modell)
- Ny dokumenttyp(er) 'produktblad_eldstad', 'produktblad_skorsten', 'monteringsanvisning_eldstad', 'monteringsanvisning_skorsten' hamtas pa samma satt som DoP (samma kalla, samma felhantering: saknas filen -> inget i zip, ingen krasch). 0186.json: produktinformation.dokument = dessa fyra (konstruktionshandling bort dar). Ovriga kommuner andras inte. Kundguidens bilagelista for 0186 visar dem under 'Produktinformation' nar de finns.
- Finns dokumenten INTE i registret: andra ingenting i koden; skriv i rapporten exakt vad som saknas (kolumner/filer) och ett forslag. SAMLAT: STOPP.
- Nya tester i tests/test_lidingo_produktinfo_586.py: 0186 zip innehaller produktblad/monteringsanvisning nar modellen har dem; saknas de -> zip utan dem och generate 200; 0160 oforandrad fillista.
- Kor test_lidingo_produktinfo_586, test_kommunprofil_571, test_kommunprofil_572 och filer under tests/ som innehaller 'konstruktionshandling' (grep -l). HELA SVITEN KORS INTE.
- Commit 'Lidingo: Produktinformation = produktblad + monteringsanvisning (586)' och push. Rapport output/korningar/586/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
