# Session 610 — Deploy av 594-609 (ersatter 604)

## ATO — forkontroll

STOPP.

Forkontrollen enligt spec ror 609:s utfall:
> output/ko/609 ska ha KLAR och output/korningar/609/rapport.md sista raden SAMLAT: OK; annars STOPP (bara ATS).

Kontroll av 609:s KLAR-fil:
```
$ ls /Users/max/StartKlart/output/ko/609/KLAR
/Users/max/StartKlart/output/ko/609/KLAR
```

Kontroll av sista raden i 609:s rapport:
```
$ grep -n "SAMLAT:" /Users/max/StartKlart/output/korningar/609/rapport.md
90:SAMLAT: STOPP (ATL kvar att göra; ATM och commit/push levererade)
```

Forvantat: `SAMLAT: OK`. Fick: `SAMLAT: STOPP (ATL kvar att göra; ATM och commit/push levererade)`.

Enligt 609:s forslagsavsnitt saknas regelhookens `Regelandring godkand: _kanda_forekomster` i den promptkorningen; `tests/test_regelgaranti_434.py` kundes darfor inte koras gron i 609. Ingen suite korkd i 610 for det motverkar STOPP-regeln i specen ("STOPP (bara ATS)").

Nyckelord: passed — EJ TILLAMPLIGT (STOPP).

Status: STOPP (609-rapportens sista rad ar SAMLAT: STOPP, inte SAMLAT: OK).

## ATP — deploy

EJ KORD (STOPP i ATO; specen sager "annars STOPP (bara ATS)").

## ATQ — kontroll efter deploy

EJ KORD (STOPP i ATO).

## ATR — dokumenten

EJ KORD (STOPP i ATO; specen sager "bara ATS").

## ATS — avslut

Lokal server stoppad fore rapport:
```
$ bash scripts/server.sh status
stoppad
```

Port 8000 fri:
```
$ lsof -iTCP:8000 -sTCP:LISTEN ; echo exit=$?
exit=1
```

granska.py:
```
$ python3 scripts/granska.py --session 610 --bas ae3138f
SKREV /Users/max/StartKlart/output/granskning/610.md
```

gallra_lokalt.py:
```
$ python3 scripts/gallra_lokalt.py --radera
Antal: 0
Raderade: 0
```

spegla_docs.py:
```
$ python3 scripts/spegla_docs.py
Speglat 42 filer till /Users/max/StartKlart/output/docs
```

Nyckelord: granska — OK.

Status: OK.

## Forslag

- Komplettera 609:s prompt med `Regelandring godkand: _kanda_forekomster` och kor en 609b som slutfor ATL (lagger till NVI 3000-text-forekomsterna i `data/regler/_sparrar/kanda_forekomster.json`) + `tests/test_regelgaranti_434.py` gront. Nar den avslutas med `SAMLAT: OK` kan 610 koras om. Nytta: forkontrollens STOPP-regel uppfylls, deploy av 594-609 kan ga vidare. Risk: om hookens id-utledning ar den avsedda ar formatandringen i prompten tillrackligt; annars behover `_id_av_regelfil` ses over separat (utanfor 609).
- Overvag en liten rapporterings-hook som avslojar om en 585-arvd STOPP-regel ("ska ha SAMLAT: OK") inte uppfylls redan vid prompt-start (dvs. laser `output/korningar/<N-1>/rapport.md` innan sviten startas). Nytta: STOPP ses direkt utan att boja ATO:s procedurer. Risk: ytterligare specifikt vetande i hook; pavisas lamplig om matching ar robust.

## HEAD

```
HEAD lokalt:   074f5ce0b65a4b3f364b1de0d98648891b519e04
origin/main:   074f5ce0b65a4b3f364b1de0d98648891b519e04
VPS:           ej kontrollerad (STOPP i ATO - ingen ssh mot servern)
```

SAMLAT: STOPP (ATO; bara ATS kord)
