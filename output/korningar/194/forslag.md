`scripts/granska.py` kan logga vilka poster som filtrerats bort (grep/rg utan traff) i en liten rubrik "Filtrerade poster" sa att man ser filtret trader in; nytta: synlig audit-rad, risk: lite mer text.
`scripts/e2e_prod.py` kan ta `--fv-timeout` och `--fv-forsok` som argument sa att retry-logiken styrs ur specen i stallet for hardkodat 15 000 ms; nytta: lattare prova olika varden, risk: en flagga till.
`tests/test_nedladdningslank_194.py` kan utokas med test for `/h/<token>` som gatt ut (status 410 ur `_utgangen_html`); nytta: haller `hamta_handlingar`-grenen tackt, risk: ingen.
