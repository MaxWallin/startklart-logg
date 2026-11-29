# Kort granskning session 648

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-26T19:45:57Z exit=1 python3 -m pytest /Users/max/StartKlart/tests/test_inget_register_648.py /Users/max/StartKlart/tests/conftest.py /Users/

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_inget_register_648.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BBN - andring (OK)
## BBO - tester (STOPP for commit)
## BBP - avslut (EJ KORD)

## FORSLAG
1. Max beslutar om tests/test_visa_skorsten_472.py:56 ska uppdateras sa att pastaendet matchar den nya kundsynliga matt-rutan (t.ex. kontroll av `matt-ruta-kompakt` istallet for `'Ur registret:'`). Nar testet ar uppdaterat kan commit och push koras.
2. Kundsynlig 'register'-text i genererade handlingar (PDF via startklart/generators/): sokning visar endast Python-identifierare (`pdfmetrics.registerFont`, `regelregister`), inga kundsynliga strangar. Inget att flagga for Max har.
3. HTML-kommentar (index.html:565, 635, 728) och JS-variabel-/funktionsnamn (eldKundflodeApplyRegister, SK_MODELLER, Registerflode-kommentarer) nar 'register' men visas inte for kunden. Lamnar orort per spec.
