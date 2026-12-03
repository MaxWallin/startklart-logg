# Rapport session 756

## BNM - jamforelse

Status: OK

Las spec:

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/756_fasC_diff.md
    3051 /Users/max/StartKlart/output/spec/756_fasC_diff.md
```

Spec-storleken matchar spec (3051 bytes). Endast ko/756 \u00e4r PAGAR, inga andra ko-sessioner i konflikt:

```
$ bash scripts/k.sh bash -c 'for d in /Users/max/StartKlart/output/ko/*/; do if [ -f "$d/PAGAR" ] && [ ! -f "$d/KLAR" ] && [ ! -f "$d/AVBRUTEN" ]; then echo "PAGAR: $d"; fi; done'
PAGAR: /Users/max/StartKlart/output/ko/756/
```

Guides genererade via samma kod som 737 (kundguide._bygg_steg). Alla 7 profiler saknas i startklart/data/kommuner/, s\u00e5 kundguiden faller tillbaka pa tre generiska steg (samma som fas B innan 749):

```
$ bash scripts/k.sh python3 /Users/max/StartKlart/output/kartlaggning_756/gen_guide.py
OK 0126 -> /Users/max/StartKlart/output/kartlaggning_756/guide_0126.txt
OK 0182 -> /Users/max/StartKlart/output/kartlaggning_756/guide_0182.txt
OK 0136 -> /Users/max/StartKlart/output/kartlaggning_756/guide_0136.txt
OK 0120 -> /Users/max/StartKlart/output/kartlaggning_756/guide_0120.txt
OK 0127 -> /Users/max/StartKlart/output/kartlaggning_756/guide_0127.txt
OK 0138 -> /Users/max/StartKlart/output/kartlaggning_756/guide_0138.txt
OK 0125 -> /Users/max/StartKlart/output/kartlaggning_756/guide_0125.txt
```

Alla 7 forslag_<kod>.json ar giltig JSON:

```
OK forslag_0120.json
OK forslag_0125.json
OK forslag_0126.json
OK forslag_0127.json
OK forslag_0136.json
OK forslag_0138.json
OK forslag_0182.json
```

diff.md (nyckelord: diff.md) innehaller sammanfattning overst (avvikelser per kommun, avvikelser per omrade, MATRIS kodandring, ordning for genomforande, valbara utan ritmotor del b) och sju per-kommun-tabeller (0126, 0182, 0136, 0120, 0127, 0138, 0125) enligt specen.

Radantal:

```
$ bash scripts/k.sh wc -l output/kartlaggning_756/diff.md output/kartlaggning_756/*.json
     290 /Users/max/StartKlart/output/kartlaggning_756/diff.md
      75 /Users/max/StartKlart/output/kartlaggning_756/forslag_0120.json
      68 /Users/max/StartKlart/output/kartlaggning_756/forslag_0125.json
      62 /Users/max/StartKlart/output/kartlaggning_756/forslag_0126.json
      67 /Users/max/StartKlart/output/kartlaggning_756/forslag_0127.json
      63 /Users/max/StartKlart/output/kartlaggning_756/forslag_0136.json
      70 /Users/max/StartKlart/output/kartlaggning_756/forslag_0138.json
      68 /Users/max/StartKlart/output/kartlaggning_756/forslag_0182.json
     763 total
```

Kort sammanfattning av diff:

- Alla 7 profiler saknas; diff.md listar hela profilen som avvikelse (D) per kommun.
- (N)-poster totalt: 0126 auto_beslut_val, 0182 sokanderoll+bilaga_intyg, 0120 ny plattform+intygan+egna falt, 0125 intygan_steg; 0127/0138/0136 kraever ingen ny kod.
- Samma kanda lucka som 0114 (del b ritmotor sektion/gavelfasad) tr\u00e4ffar 0136 Haninge, 0138 Tyreso och 0182 Nacka. 0120 Varmdo kraver inte sektionsritning men har strikt 45 MB totalt + "en eldstad per arende".
- Varmdo 0120 \u00e4r enda med ny plattform: sokigo_varmdo_eldstad (service.varmdo.se/ELDSTAD). Avgift 4215 kr - citeras bara dar den stod i kartlaggningen.
- Valbara direkt efter profil: 0127 Botkyrka, 0125 Ekero, 0126 Huddinge (med handlaggarval). Ej valbara utan ritmotor del b: 0136, 0138, 0182. 0120 villkorat (valbar vid fasad=invandig).
- Punkterna specen namner (plattform+sista knapp; auto-beslut Huddinge/Nacka/Varmdo; Varmdo 5 obligatoriska; sektionsritning 0136/0138; Ekero Intygan; byggnadstyper exakt; bilagerubriker exakt; filregler; kartpunkt; byggstartsdatum; kontaktfalt; "Paverkas fasad") ar alla taeckta i diff.md.

Nyckelord: diff.md

## BNN - avslut

Status: OK

Inga andringar utanfor output/:

```
$ bash scripts/k.sh git -C /Users/max/StartKlart status --short
(ingen output)
```

HEAD lokalt och origin/main oforandrade fran start:

```
$ bash scripts/k.sh git -C /Users/max/StartKlart rev-parse HEAD
78e2d5f7fb3110cb180bb96ec0c9f439127ea8a1
$ bash scripts/k.sh git -C /Users/max/StartKlart rev-parse origin/main
78e2d5f7fb3110cb180bb96ec0c9f439127ea8a1
```

Filer i output/kartlaggning_756/:

```
$ bash scripts/k.sh ls output/kartlaggning_756/
diff.md
forslag_0120.json
forslag_0125.json
forslag_0126.json
forslag_0127.json
forslag_0136.json
forslag_0138.json
forslag_0182.json
gen_guide.py
guide_0120.txt
guide_0125.txt
guide_0126.txt
guide_0127.txt
guide_0136.txt
guide_0138.txt
guide_0182.txt
```

Nyckelord: SAMLAT

## Forslag

- Nasta session (dagchatten): bygg profilerna i prioritetsordning fran diff.md (0127 -> 0138 -> 0136 -> 0125 -> 0126 -> 0182 -> 0120). Undvik 0182+0136+0138 i pilotkontroll tills ritmotor del b (sektion/gavelfasad+skorstenens hojd over taktackning) ar klar.
- Beslut Max infor dagchatten: (1) Huddinge 0126 - ska kundguiden rekommendera handlaggare (ger med kontrollplan+DoP+situationsplan via Ovriga filtyper) eller automatiskt beslut (f\u00f6rlorar dessa tre)? (2) V\u00e4rmd\u00f6 0120 - hur reder guiden ut "en eldstad per arende" om kunden installerar flera? (3) Nacka 0182-intyget om skorsten >=1 m over tacktaktning + over nock - vill vi vanta till ritmotor del b eller mejla intyget utan ritningsstod?
- Ingen kommun i Fas C ar farbart pilotklar an. Overvag att l\u00e4gga in profilerna 0127/0125 utan "pilot: true" flaggan sa att de ar kalibrerade n\u00e4r Max vill utoka piloten.
- Regelexpert-granskning bor koras pa 0120 (avgift, obligatorisk byggstart, "en eldstad per arende") och 0126 (auto-beslut-rutt) innan profilerna byggs.
- Sektionsritning + skorstenshojd: samma underliggande arbete som 0114 blockerar nu 4 av 7 kommuner. Prioritering av ritmotor del b vore fordelaktigt.

## Slutrad

HEAD lokalt: 78e2d5f7fb3110cb180bb96ec0c9f439127ea8a1
origin/main: 78e2d5f7fb3110cb180bb96ec0c9f439127ea8a1
git branch --show-current: main
git status: (ingen output)
VPS ej kontrollerad.
