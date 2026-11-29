# Session 535 — Avslutsrapport

## AER — jamforelse
Status: OK

Regelexpert-underagent anropad (.claude/agents/regelexpert.md). Underlaget renderat: fasadritning fran output/exempel_523/Fasadritning_exempel_Lahall_12_9.pdf (2 blad) renderad till PNG via pymupdf. Planritningsbilderna fanns redan.

Granskningens leveranser (filer under output/regelexpert/535/):

```
10585 /Users/max/StartKlart/output/regelexpert/535/jamforelse.md
 6227 /Users/max/StartKlart/output/regelexpert/535/granskning.md
```

Nyckelord: jamforelse.md

Toppfynd (prio-1 forst):
- Planritningen saknar namnruta/ritningshuvud (fastighet, ritningsslag, datum, ritad av, ritningsnr, skala som falt). Vallentuna explicit (vallentuna_eldstad.txt:73-74).
- Planritningen saknar norrpil och skalstock. Vallentuna kraver norrpil pa situationsplan (vallentuna_eldstad.txt:76).
- Planritningen ar omoblerad. Vallentuna kraver moblering "sa att tillgangligheten kan granskas" (vallentuna_eldstad.txt:77).
- Vi skickar inget situationsplan i exempelpaketet. Vallentuna och Norrtalje listar det som obligatoriskt.
- Danderyd vill "alla fasader som paverkas av skorsten" — vara 2 blad (1 langsida + 1 gavel) ar bara delvis svar.
- Taby sager "Planritning for samtliga plan" — vart exempel ar enplan; rokkanal genom overvaning saknas i sa fall.
- Matt i meter vs millimeter — Vallentuna sager "Alla matt ska anges i millimeter"; vi har "0,7 m", "4,92 m", "12,4 m".
- Fasadritningens "ANMARKNINGAR"-kolumn pa blad 1 kan bli svarlast vid A4-utskrift (prio-2).
- SS 32271:2016 kunde INTE verifieras publikt (0 traffar pa sis.se for "SS 32271", "ritningar bygglov", "bygglov", webfetch 2026-11-14) — standardbeteckningen bor bekraftas.
- Boverket-2026-rapporten "En gemensam vag for PBL-arenden" hittades inte publikt via boverket.se.

Mejltexten v3 bor justeras innan utskick:
- Vallentuna-tillagg fraga 11: deras sida sager 1:100 for fasad, inte 1:50 — omformulera fragan.
- Vallentuna-tillagg fraga 12: pastaendet om 9 kap. 15 \u00a7 PBL 2025-12-01 ar inte verifierat i vara kallor — formulera som ren fraga.
- Lagg en fraga till alla kommuner om namnruta, norrpil, skalstock och moblering pa planritning ar krav for eldstadsanmalan.

## AES — avslut
Status: OK

Inga commits gjorda. Rapporten aven skriven till /Users/max/StartKlart/output/korningar/535/rapport.md.
Nyckelord: granska.

```
HEAD lokalt : 75d2dc8af8a04684534489eba954e77a9da5d7be
origin/main : 75d2dc8af8a04684534489eba954e77a9da5d7be
VPS         : ej kontrollerad
```

## Forslag
- Komplettera planritningen (bade variant 523 och 532) med namnruta, norrpil och skalstock innan Max skickar dem till pilotkommunerna — det fangar prio-1-gapet som Vallentuna uttryckligen kraver utan att pavera innehallet i ritningen.
- Utoka docs/regler/kallor/ med norrtalje_eldstad.{html,txt} (sidan finns och gav konkreta krav; idag bara norrtalje_bygga och norrtalje_lovbefriade sparade) + SKR exempelritningar PDF.
- Lat Max bekrafta SS 32271:2016-beteckningen eller koppla av referensen helt, eftersom den inte kunde verifieras publikt. Alternativt kopa in standarden till docs/regler/kallor/.
- Bygg "ny vs befintlig"-teckenforklaring i planritnings-generatorn — kommunerna namner det inte uttryckligen men det ar standard och forenklar granskningen.
