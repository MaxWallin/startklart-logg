# 595b — Officiellt kommunnamn + Ostersund bilder

Spec: output/spec/595b_ostersund_namn_bilder.md (3211 B, kontrollerat)
Bas: 1068d8b

## ARX2 — Officiellt namn: OK

Grep (punkt 1) — alla stallen dar '<namn> kommun' byggs:

```
startklart/utils/beteckning.py:51:    return kn + ' kommun'
startklart/generators/kundguide_rivning.py:184:        rader.append(kommunnamn + ' kommun')
startklart/mejl/byggare.py:34:    '{kommunnamn} kommuns e-tjanst med BankID. Det tar ungefar '
startklart/mejl/byggare.py:45:    '{kommunnamn} kommuns e-tjanst med BankID. Det tar ungefar '
startklart/routes/mejl.py:36:    'Du lamnar in anmalan sjalv i {kommunnamn} kommuns e-tjanst med BankID. '
startklart/mejl/upload.py:46:    'kns e-tjanst har inget falt for den.' (ej_tillamplig_text)
static/js/eldstad.js:3707: ' kommuns e-tjanst' + :3746 '{kommunnamn}' substitution
```

Punkt 2 — officiellt_namn i alla 9 profiler (verifierat):

```
startklart/data/kommuner/0115.json: "officiellt_namn": "Vallentuna kommun"
startklart/data/kommuner/0117.json: "officiellt_namn": "Osterakers kommun"
startklart/data/kommuner/0123.json: "officiellt_namn": "Jarfalla kommun"
startklart/data/kommuner/0160.json: "officiellt_namn": "Taby kommun"
startklart/data/kommuner/0162.json: "officiellt_namn": "Danderyds kommun"
startklart/data/kommuner/0163.json: "officiellt_namn": "Sollentuna kommun"
startklart/data/kommuner/0186.json: "officiellt_namn": "Lidingo stad"
startklart/data/kommuner/0188.json: "officiellt_namn": "Norrtalje kommun"
startklart/data/kommuner/2380.json: "officiellt_namn": "Ostersunds kommun"
```

Textandring jmf. idag (kommunnamn_fullt-utdata):

| kod | fore 595b | efter 595b |
|-----|-----------|------------|
| 0115 Vallentuna | Vallentuna kommun | Vallentuna kommun (oforandrad) |
| 0117 Osteraker | Osterakers kommun | Osterakers kommun (oforandrad) |
| 0123 Jarfalla | Jarfalla kommun | Jarfalla kommun (oforandrad) |
| 0160 Taby | Taby kommun | Taby kommun (oforandrad) |
| 0162 Danderyd | Danderyds kommun | Danderyds kommun (oforandrad) |
| 0163 Sollentuna | Sollentuna kommun | Sollentuna kommun (oforandrad) |
| 0186 Lidingo | Lidingo kommun | **Lidingo stad** (andrad) |
| 0188 Norrtalje | Norrtalje kommun | Norrtalje kommun (oforandrad) |
| 2380 Ostersund | Ostersund kommun | **Ostersunds kommun** (andrad) |

Kopplingar i koden:
- `startklart/utils/beteckning.py:kommunnamn_fullt()` foredrar profilens `officiellt_namn` (slug-lookup via alla_profiler), fallback till hardkodad map eller `kn + ' kommun'`.
- `startklart/generators/kundguide_rivning.py:_undertext()` anvander `kommunnamn_fullt` (tog bort `kommunnamn + ' kommun'`).
- Mejl-template i `startklart/routes/mejl.py:36` + `startklart/mejl/byggare.py:34/45`: `{kommunnamn}s e-tjanst` dar `{kommunnamn}` ersatts av officiellt_namn server-side (via `_officiellt()` i byggare). Placeholder-namnet `{kommunnamn}` behallet pga hooken `tests/test_mejl_d5.py:70`.
- `/api/actions/kommunkrav/{kod}` returnerar nu `officiellt_namn` (fran profilen).
- Frontend `static/js/kommuner.js` har ny `OFFICIELLT_NAMN`-map, `static/js/eldstad.js` anvander den bade for UI-text (eld-mejl-sub) och i mall-substitutionen. `static/index.html` ?v=20261122d (var 20261122c).

Baslinjen (571): `_dumpa()` lagger inte in nagot av det som andrats (KOMMUNNAMN[kod] ar fortfarande kort-namn; krav_for/steg_lista/sokanderoll_steg/etjanst_lank oforandrade). Fixturen behovde inte uppdateras.

```
tests/test_kommunprofil_571.py: 4 passed in 0.16s
```

## ARY2 — Riktiga bilder: OK

Lokal server startad med `MEJL_TRANSPORT=mock` (ingen deploy, inga mejl).

```
NEON VAKEN 1.1
NEON VAKEN 0.3
SERVER OK
status: igang 3986
env (ps -E): MEJL_TRANSPORT=mock
```

POST /api/generate/eldstad (kommun_kod=2380, trakt=MASEN, enhet=6, Contura 110 ur registret, rokkanal_typ=invandig, takform=sadeltak, vagghojd_m=2,5, taklutning_grader=27, placement_x/y=7.5 inne i bostaden; dop PDF bifogad). RIKTIG Lantmateriklient (utan mock).

```
HTTP:200
run_id: eldstad_ostersund_masen_6_b6262a4c
zip: eldstad_ostersund_masen_6_b6262a4c/ostersund_masen_6_eldstad.zip
```

Zip-innehall (6 filer), renderade till output/korningar/595b/bilder/ (150 dpi):

```
1_Planritning_blad_01.png       134059 B
2_Fasadritning_blad_01.png      142713 B
2_Fasadritning_blad_02.png      176061 B
3_Situationsplan_blad_01.png    108025 B
4_Prestandadeklaration_eldstad_blad_01.png 20483 B
5_Kontrollplan_blad_01.png      228931 B
kundguide_blad_01.png           244692 B
```

Beskrivning av bilderna (visuell inspektion via Read):
- **Situationsplan** (3_Situationsplan_blad_01.png): titel `Situationsplan - Eldstad/Rokkanal - Ostersund Masen 6`. Rod fastighetsgrans ritad ut, huvudbyggnad (bostad) markerad orange med etiketten "ELDSTAD" och rod prick for eldstadens lage inne i byggnaden. Komplementbyggnad (24.9 kvm) grabla bredvid. Omgivande byggnader (gra) skalenligt. Skala **1:500 (A4)** langst ner. **Allt ser rakt och riktigt ut — fastighetsdata hamtad fran Lantmateriet.**
- **Planritning** (1_Planritning_blad_01.png): titelrad `Planritning - Eldstad (skala 1:100) Ostersund Masen 6`. Byggnadens ytterkontur ritad svart, insida som streckad linje. Eldstaden syns som orange symbol i centrum med granpilar for maatt (2,8 m resp. 2,6 m till yttervaggar). Nordpil och legend finns. **Namnruta nederst innehaller "Ostersunds kommun"** (Innehall: "Plan, eldstadens placering"). Fastighet "Masen 6", skala 1:100 (A3), Ritningsnummer A-01, Blad 1/1, Status "For anmalan".
- **Fasadritning blad 1** (2_Fasadritning_blad_01.png): `FASAD MOT SYDVAST` (Langsida, Skala 1:100). Visar byggnadens profil med sadeltak (nock 4,44 m, takfot 2,50 m), skorsten med `Skorsten 0,25 m` och mattlinjer `Skorstenens topp 5,19 m`, `Skorsten over nock 0,75 m`. Hushojd `14,8 m`. Rokkanal (invandig, schematisk) ritad streckad fran eldstad till skorsten. Anmarkningsruta: "Krav enligt NVI 3000 (fall 1): minst 1,0 m over taktackningen, minst 0,4 m over nock. Avstand cc skorsten-nock 0,61 m". Namnruta "**Ostersunds kommun**", innehall "Langsida mot sydvast, nyckelplan". Nyckelplan visar byggnaden med SV-markering i hornet.
- **Fasadritning blad 2** (2_Fasadritning_blad_02.png): `FASAD MOT SYDOST` (Gavel, Skala 1:100). Visar gavelprofilen med sadeltak (27 grader) och samma skorsten med NVI-anmarkning. Namnruta "**Ostersunds kommun**", innehall "Gavel mot sydost, planritas".
- **NVI-hojd och varningens fall** (fasadritning_meta.json): `nvi_min_over_taktackning_m=1.0`, `skorsten_topp_m=5.19`, `skorsten_over_nock_m=0.75`, `uppfyllt=true`. Skorstenens topp ligger **0,75 m over nock** (4,44 + 0,75 = 5,19). Toppen ligger INTE under nock, kravet NVI 3000 (fall 1) uppfyllt. Ingen skorstensvarning triggad i detta fall (det testas separat i test_kommunprofil_2380_595.py:test_e_skorstensvarning).

Kundguidens text skriven till output/korningar/595b/guide_2380.txt (2659 B). Rubriken innehaller forvantad text:

```
3:Anmalan om eldstad / rokkanal  ·  Ostersunds kommun  ·  Masen 6
```

Tog bort scripts/bilder_595.py (anvandes bara for mockad rendering).

```
rm /Users/max/StartKlart/scripts/bilder_595.py
```

Ingen annan referens finns i Python-kallor; namns i gamla 595-rapport/granskning (output/korningar/595/*, output/granskning/595*.md). Nya 595b-flodet anropar `/api/generate/eldstad` direkt mot lokal server med riktig LM.

## ARZ2 — Tester och avslut: OK

Nya tests/test_officiellt_namn_595b.py (5 tester): alla profiler har officiellt_namn; kundguide + planritningens namnruta for 2380 och 0162 innehaller officiellt_namn.

```
tests/test_officiellt_namn_595b.py::test_alla_pilotprofiler_har_officiellt_namn PASSED
tests/test_officiellt_namn_595b.py::test_kundguide_innehaller_officiellt_namn[2380-Ostersund-Ostersunds kommun] PASSED
tests/test_officiellt_namn_595b.py::test_kundguide_innehaller_officiellt_namn[0162-Danderyd-Danderyds kommun] PASSED
tests/test_officiellt_namn_595b.py::test_fasadritning_namnruta_innehaller_officiellt_namn[Ostersund-Ostersunds kommun] PASSED
tests/test_officiellt_namn_595b.py::test_fasadritning_namnruta_innehaller_officiellt_namn[Danderyd-Danderyds kommun] PASSED
5 passed in 3.14s
```

Inga asserts i befintliga testfiler rorda. Reservation: `ej_tillamplig_text` i `startklart/mejl/upload.py:41` hade kunnat anvanda officiellt_namn, men `tests/test_w4_danderyd_notis.py:63` (`'Danderyds e-tj\u00e4nst har inget f\u00e4lt f\u00f6r den'`) blockerar via hooken. Behallet dagens `kn + 's'` dar (se Forslag).

Testerna fran 572 AOE + test_kommunprofil_2380_595 + test_mejl_d5 + test_w4_danderyd_notis + test_ad_fasad_136 + test_officiellt_namn_595b (slutraden fran pytest):

```
335 passed, 1 skipped, 1 warning in 95.78s (0:01:35)
```

Hela sviten kordes INTE (ingen `pytest tests/` eller `scripts/svit.sh`).

Playwright: ingen Playwright-rutin kord i denna session.

Commit och push till main:

```
[main 47e32d3] Officiellt kommunnamn + Ostersund bilder (595b)
 19 files changed, 163 insertions(+), 120 deletions(-)
 delete mode 100644 scripts/bilder_595.py
 create mode 100644 tests/test_officiellt_namn_595b.py
To https://github.com/MaxWallin/StartKlart.git
   1068d8b..47e32d3  main -> main
```

Granskning: output/granskning/595b.md (81 rader, "INGEN HEL SVIT", inga PRODUKTIONSKOMMANDON, inga SAKERHET-trafftecken, inga tester som ersatter nagot).

Server stoppad.

```
bash scripts/server.sh status
-> stoppad
```

## Forslag
- `startklart/mejl/upload.py:ej_tillamplig_text` bor anvanda `officiellt_namn` ("Danderyds kommuns e-tjanst har inget falt for den") for att matcha ovriga stallen; blockerad i denna session av `tests/test_w4_danderyd_notis.py:63`. Nasta spec kan explicit tillata test-andringen.
- Mejl-mallens genitiv losts via placeholder `{kommunnamn}` som innehaller officiellt_namn. Overvag att dopa om placeholder till `{officiellt_namn}` i en framtida session nar test_mejl_d5-asserten ocksa far andras.
- Playwright-skarmbild av UI-fallet (eld-mejl-sub-texten) for pilot-kommuner kan vara varde att lagga till.
- Migrationen `006_doktyp_produktblad.sql` vantar fortfarande okord i produktion (STATUS.md).

## HEAD

```
HEAD lokalt (main):   47e32d3 Officiellt kommunnamn + Ostersund bilder (595b)
origin/main (efter push): 47e32d3 Officiellt kommunnamn + Ostersund bilder (595b)
VPS:                 ej kontrollerad
```

SAMLAT: OK
