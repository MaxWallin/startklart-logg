# Kort granskning session 439

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-07T08:22:26Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## QG — baslinje och kartlaggning
Status: STOPP (orsak: ett annat test laser den gamla rutans text; spec saker 'STOPP efter QG med lista fil:test:rad').
## QH — kod och register
Status: EJ KORD (orsak: STOPP vid QG; bedomning-logiken ej andrad, register ej andrat, actions/__init__.py 'conditions' ej flyttad).
## QI — tester och bilder
Status: EJ KORD (orsak: STOPP vid QG; inga tester kordes, inga bilder tagna).
## QJ — avslut
Status: EJ KORD (orsak: STOPP vid QG; ingen commit, ingen push, STATUS.md ej andrad, spegla_docs.py ej kord).

## FORSLAG
1. Lagg till `tests/test_rivning_default_223.py` i radan "Tillatna testandringar" i nasta prompt (tillsammans med test_rivning_bedomning_227.py), sa att rutans text-assertion kan uppdateras samtidigt som static/index.html byts. Nytta: foljer sessionens avsikt att byta rutans text. Risk: tva tester far andras samma session, men bara assert-raden i den aktuella radens text.
2. Flytta ocksa 'Nej, inget sarskilt galler'-rutans undertext samma session — den innehaller i dag "Byggnaden har bygglov och saknar kulturhistoriskt varde", vilket matchar samma pbl-logik som den nya rutan (PBL 9:45 § 2). Nytta: samstammig text. Risk: ingen.
3. Lagg till regelexpertens slutsats om kulturhistoriskt vardefull byggnad utanfor detaljplan (44 § 2-3 -> rivningslov) i rivningsregler.json som eget falt eller som egen regelpost, innan nasta forsok. Nytta: UI/server kan citera ur registret utan att hardkoda. Risk: kraver Max 'Regelandring godkand'.
