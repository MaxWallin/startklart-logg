Flytta `_granspunkter_c` + `lm.find_granspunkter`-anropen ur routes nu när datan inte används någonstans — ger kortare parallellrunda och minskar koppling till Lantmäteriets GPKG-läsning. Risk: fler tester som mockar `find_granspunkter` behöver uppdateras (`test_gra_karta_263.py` patchar `_granspunkter_c`), så kräver egen beteckning med utökade tillåtna teständringar.
Session 376:s screenshot av steg 2 (iPhone) visar hela Entreprenör-sektionen (ORG.NR, KONTAKTPERSON, TELEFON, E-POST). Session 374:s produktionsbilder visar bara Företagsnamn eftersom `eldKundflodeApplyFalt` kördes efter `/api/actions/kommunkrav/0160`. Hjälpscriptet `output/e2e_376/ta_bilder.py` kallar `eldWizStep(2)` direkt och hoppar över det anropet — ingen produktionsrisk, men framtida scripts bör kalla `eldKundflodeApplyFalt('0160')` först för representativa KUNDFLODE=1-bilder.
HEAD lokalt: `13819c63edfe099a102a0865787afdf8809212e2`
origin/main: `13819c63edfe099a102a0865787afdf8809212e2`
VPS: ej kontrollerad
