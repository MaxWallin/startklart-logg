test_steg3_355.py::test_klick_utanfor_inner_men_innanfor_ytter_snappar_till_inner faller: eldPlacement snappar till (6, 4.5) i stallet for (11.4, 4.5). Berors inte av 642b/640. Bor utredas separat; kan vara regression i Steg 3-klickhanteringen eller flaky Playwright. Verktyget `@_SKIP` triggade inte (servern var uppe under Fas A).
Om testet visar sig vara flaky foreslas antingen stabilisering eller tillagg till STOPP-regelns vitlista i kommande deploy-spec.
Deployet av 642b (fasadritning med eldstad+streckad rokkanal vid befintlig skorsten) och 640 (skordaren) far vanta till BAR passerar rent.
--
HEAD lokalt : ee7b7d90f87e2b762e0d92c33b7e3eaed96d5b2b
origin/main : ee7b7d90f87e2b762e0d92c33b7e3eaed96d5b2b
VPS         : fb740a0 (laste i forsta BAS-kommandot innan STOPP)
