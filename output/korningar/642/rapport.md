## Avslutsrapport session 642

### BBC - rattning
STOPP: fel storlek pa specfilen. Prompten anger 2798 bytes. `bash scripts/k.sh wc -c` pa filen returnerar 2880 bytes. Enligt prompten: "Fel storlek: STOPP."

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/642_eldstad_invandig_befintlig.md
    2880 /Users/max/StartKlart/output/spec/642_eldstad_invandig_befintlig.md
```

Inget lastes, inget andrades, inga tester kordes.

### BBD - tester
EJ KORD (STOPP efter storlekskontrollen av specfilen).

### BBE - avslut
Ingen commit, ingen push. Inga filer utanfor output/korningar/642/rapport.md har andrats.

### Forslag
- Uppdatera prompten till 2880 bytes, eller atergardera specfilen till 2798 bytes (ex. om en osynlig redigering lagt till 82 bytes). Samma spec maste sedan koras om med korrekt angiven storlek i prompten.

### HEAD / origin / status
```
HEAD main:    fb740a08a9f771f3c97d2b5821d7b2f9067df109
origin/main:  fb740a08a9f771f3c97d2b5821d7b2f9067df109
git status:   (ren)
```
VPS ej kontrollerad.

SAMLAT
