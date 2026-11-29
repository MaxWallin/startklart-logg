# Kort granskning session 442

## COMMITS
b6bd95e docs: StartKlart OS kunskapsindex (session 442)

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_os_index_442.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## QR — baslinje och kallor
Status: OK.
## QS — index
Status: OK. Nyckelord: kategorier.json.
## QT — prov och avslut
Status: OK. Nyckelord: granska.

## FORSLAG
- Lagg till ett nattjobb som regenererar `docs/os/<id>.md` nar `output/natt/backlog.md`, `output/beslutslogg.md` eller `data/regler/*.json` andras — annars drar indexet ivag fran kallan. Nytta: regelgarantins princip 'ingen fakta ur minnet' bevaras i OS-indexet. Risk: nattens granskningsgrej kan missa om regenereringen laggs utanfor hooken.
- Flytta `output/os_442/rakna.py` till ett permanent `scripts/os_index_raknare.py` sa nasta session kan kora den utan att skriva nytt skript. Nytta: snabbare spar nasta gang. Risk: script-katalogen vaxer; motivera i docs/ref/.
- Lagg till en kategori `delprojekt-nvdb-vagar` eller flytta NVDB-raden ur STATUS.md till `docs/os/delprojekt-situationsplan.md` — den star i STATUS.md 'Nasta' men saknas i OS-indexet. Nytta: fullstandigare bild i chatten 'Produkt'.
