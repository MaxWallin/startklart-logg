# Kort granskning session 642

## COMMITS
(inga)

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
### BBC - rattning
STOPP: fel storlek pa specfilen. Prompten anger 2798 bytes. `bash scripts/k.sh wc -c` pa filen returnerar 2880 bytes. Enligt prompten: "Fel storlek: STOPP."
### BBD - tester
EJ KORD (STOPP efter storlekskontrollen av specfilen).
### BBE - avslut

## FORSLAG
- Uppdatera prompten till 2880 bytes, eller atergardera specfilen till 2798 bytes (ex. om en osynlig redigering lagt till 82 bytes). Samma spec maste sedan koras om med korrekt angiven storlek i prompten.
