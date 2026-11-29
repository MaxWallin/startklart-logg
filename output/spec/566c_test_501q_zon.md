# 566c — test 501q: exkluderingszonen = hela nyckelplanens/planskissens ruta. Bara main, ingen deploy.

Bakgrund: 566b (output/korningar/566b/rapport.md, ANT): 501q fangar vyriktningspilen 'S' i nyckelplanen (fasadritning.py:837-851), 0,9 mm utanfor zonen fran _plan_nyckel_zon_pt (tests/test_fasadritning_tva_blad_501.py:669-670, bb[2] + 30 ur rubrikens textbredd). Ingen hjalplinje saknas. Max 2026-11-20 12:30: Godkanns — testet far rakna hela nyckelplanens ruta som undantag.

## ANZ — andring i testet
- Andra BARA _plan_nyckel_zon_pt i tests/test_fasadritning_tva_blad_501.py: zonen ska omfatta hela nyckelplanens/planskissens ritade yta (polygon, pilar, etiketter, norrpil), tagen ur ritningens geometri (t.ex. meta planskiss_bbox_mm/planskiss_norrpil_mm om de finns, annars bbox for alla ritobjekt i nyckelplanens axes/omrade) med liten marginal, inte ur textens bredd. Inga andra rader och inga andra testfiler.
- Ingen andring i startklart/.
- Visa diffen i rapporten.

## AOA — kontroll av att testet fortfarande fangar fel
- Visa att zonen inte tacker fasadens egna matt: lista for valmat_15x10 och lahall_sadeltak blad 1 och 2 vilka lodratta matt som kontrolleras (antal) fore och efter andringen; antalet fasadmatt ska vara oforandrat utom pilen 'S'.

## AOB — tester och avslut
- Kor test_fasadritning_tva_blad_501, test_fasadritning_aa, test_nock_vaderstreck_566, test_pdf_layout_370, test_planritning_namnruta_537. HELA SVITEN KORS INTE.
- Commit 'Test 501q: zon = nyckelplanens ruta (566c)' och push pa main. Rapport output/korningar/566c/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
