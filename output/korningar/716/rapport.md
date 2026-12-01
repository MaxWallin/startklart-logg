# Session 716 - Avslutsrapport

Session: 716 LAS-BAR jamforelse inloggad kartlaggning 2026-11-30 (10 kommuner) mot kommunprofiler och kundguide.
Spec: `/Users/max/StartKlart/output/spec/716_kartlaggning_mot_profiler.md` (2931 B, verifierad).
Ko-status: `output/ko/715/KLAR` finns (ingen PAGAR utan KLAR/AVBRUTEN).

Nyckelordskrav: diff.md i BIV, SAMLAT i BIW. Bada finns i filer och ovanfor.

## BIV - jamforelse

Status: OK

Las alla 10 kartlaggningsfiler + 10 profiler + 10 byggr-filer under `startklart/data/kommuner/` och `startklart/data/byggr/`.
Genererade kundguidens textdump for standardfall (ny braskamin + ny skorsten, utanpaliggande rokkanal, enbostadshus) via `startklart/generators/kundguide.py::_bygg_steg` + `startklart/mejl/upload.py::upload_rader` for alla 10 kommunkoder.
Script: `output/kartlaggning_716/gen_guide.py` (inga skrivningar i produktionsdata).

```
OK 0160 -> /Users/max/StartKlart/output/kartlaggning_716/guide_0160.txt
OK 0115 -> /Users/max/StartKlart/output/kartlaggning_716/guide_0115.txt
OK 0188 -> /Users/max/StartKlart/output/kartlaggning_716/guide_0188.txt
OK 0117 -> /Users/max/StartKlart/output/kartlaggning_716/guide_0117.txt
OK 0162 -> /Users/max/StartKlart/output/kartlaggning_716/guide_0162.txt
OK 0123 -> /Users/max/StartKlart/output/kartlaggning_716/guide_0123.txt
OK 0163 -> /Users/max/StartKlart/output/kartlaggning_716/guide_0163.txt
OK 0186 -> /Users/max/StartKlart/output/kartlaggning_716/guide_0186.txt
OK 2380 -> /Users/max/StartKlart/output/kartlaggning_716/guide_2380.txt
OK 2580 -> /Users/max/StartKlart/output/kartlaggning_716/guide_2580.txt
```

Skrev `output/kartlaggning_716/diff.md` (20928 B, Nyckelord `diff.md` uppfyllt). Innehall:
- Oversikt med antal avvikelser per kommun (5-7 st) och per omrade (eldstadsfalt, fasadfraga, byggnadstyp, kartpunkt, byggstartsdatum, mm).
- En tabell per kommun (0160, 0115, 0188, 0117, 0162, 0123, 0163, 0186, 2380, 2580) med kolumnerna Omrade | E-tjansten 2026-11-30 | Profil/guide idag | Avvikelse | Forslag, med varje forslag markerat (T)/(D)/(N).
- Slutsats med tre spar och rekommendation att losa det stora gemensamma fyndet: att kundguiden inte listar eldstadsfalten med fardiga svar.

Huvudfynd (sammanfattning):
1. Inga av profilerna levererar fardiga svar for de 6-7 obligatoriska eldstadsfalten (marke, vikt, konstruktion, installator, forbranningsluft, tilluftsintag) som kraver ny falttyp i kundguide.py + datakalla ur DoP/orderdata.
2. "Paverkas fasad"-fragan finns i 8 av 10 kommuner (saknas i 0188 och 2580 fragar annorlunda). Profilen har mappning men guiden visar inte svaret.
3. Byggnadstyperna varierar per kommun (0188 har Fritidshus, 2380 har Rad/kedjehus, 0123 saknar Tvabostadshus, 0117 saknar byggnadstypfraga helt, 2580 har "En- eller tvabostadshus").
4. 0162, 2380, 2580 krav en ritning per PDF.
5. 2380 har byggstartsdatum TVINGANDE (ÅÅÅÅ-MM-DD), 0188/0117/0123/0186 har det som *-etikett men ej enforce.
6. 2580 har flera sarfall: Referens * tvingande, "Ange rum *" tvingande, "Uppdatera kontaktuppgifter"-kryss som bor avkryssas.

## BIW - avslut

Status: OK

Inga andringar i kod, profiler, data eller tester. Inga commits. Inga tester korda.

```
$ git -C /Users/max/StartKlart status --short
(tom)
```

Filer skrivna (bara under output/, gitignorerad):
```
$ ls output/kartlaggning_716/
diff.md
gen_guide.py
guide_0115.txt
guide_0117.txt
guide_0123.txt
guide_0160.txt
guide_0162.txt
guide_0163.txt
guide_0186.txt
guide_0188.txt
guide_2380.txt
guide_2580.txt
```

Och denna rapport: `output/korningar/716/rapport.md`.

Nyckelord `SAMLAT` uppfyllt (BIW).

## Forslag

- Nasta session (717) bor fokusera pa spar 1 i diff.md: lagg till en ny tabell "Eldstadsfalt i e-tjansten" i kundguide.py som listar marke/vikt/konstruktion/installator/forbranningsluft/tilluftsintag med fardiga svar fran DoP + orderdata + standardtexter. Loser 7/10 kommuner och ar den enda andring som kraver kod (N). Resterande (T)/(D) kan goras som enkla profiluppdateringar + steg-texter i `startklart/mejl/innehall.py`.
- 2380 behover separat `marke_rokkanal`-falt (sju falt totalt) - overvag om detta ska in i kundguide.py samtidigt eller i en separat omgang.
- 2580 behover eldstadstyp-radio, vaningsval, "Ange rum", "Referens" - stort nog for egen session (kanske session efter 717).
- `profil.bilagelagen.fasadritning.lage_vid_ny_skorsten = "kravs"` for 2580 (ar valfri idag, men e-tjansten kraver den vid Ny skorsten) kan atgardas som bugg.

## HEAD

```
HEAD lokalt : 6648d08355314ef5ae5222f13daa190ae88de396
origin/main : 6648d08355314ef5ae5222f13daa190ae88de396
VPS         : ej kontrollerad (inga ssh-kommandon i denna session)
git status  : (clean)
```
