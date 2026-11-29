Utoka `produkt_status_check` i Neon till att inkludera `'utkast'`:
```
ALTER TABLE produkt DROP CONSTRAINT produkt_status_check;
ALTER TABLE produkt ADD CONSTRAINT produkt_status_check
CHECK (status IN ('skelett', 'kandidat', 'verifierad', 'utkast'));
```
Kontrollera forst om kod/UI redan hanterar status='utkast' i select- och render-vagar. Avstamning mot `startklart/regelregister.py:17` (`_STATUS_OK = ('facit', 'utkast')` ar for regler, inte for produkt).
Alternativt (om 'utkast' inte onskas i produkt-tabellen): byt plan — SMOOTH AIR 120-200 ska inte flaggas som utkast via status utan t.ex. via `specs.flaggor += ['utkast']` eller egen kolumn `kvalitetsflagga`. Da behover scripts/skriv_dop_489.py bytta UPDATE:ar och INSERT-logik. Bet.5-raden `--utkast-modell`-logiken behover ocksa anpassning.
Oavsett val: `--apply` kan sedan koras om direkt — R2 ar redan klart (`storage.exists` -> True for de 3 nycklarna), Neon skrivs med samma andringslista.
`_split_produktbeteckning` splittrar aven SMOOTH 130-200 och nu blir produktbeteckning-listan 5 st (Bet 1-4 + 'Bet 5: ... ; Bet 1,2,3 med 25 mm isolering; Bet 4,5 med 50 mm isolering' som en post). Detta ar en semantiskt korrekt forbattring (en beteckning per post), men avviker fran 489b-dryrunen. Granska gaerna att det ar onskat (CLAUDE och Max har bara pekat ut Premodul 150/200; har gors samma generella fix for alla).
