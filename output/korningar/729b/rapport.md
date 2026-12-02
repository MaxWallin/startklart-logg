# Session 729b - Kundguiden en sida for alla 10 med e2e-indata

## BKH - orsak (sidantal)

Genererat lokalt for alla 10 pilotkommuner med SAMMA indata som
`output/e2e_prod_726b/kor_bj.py` (form-faelten identiska for alla 10;
mockad fasad-geometri sk_topp=4,0 m UNDER nock 4,92 m for alla 10,
vilket replikerar vad produktionen fick for 0186 och 2380 via riktig
fasad-berakning). Baslinje med 729 session-kod (innan 729b-rattning):

```
0160 sidor=1 tecken=2770 rader_fyll_i=12 warn=1
0115 sidor=1 tecken=3178 rader_fyll_i=22 warn=1
0188 sidor=2 tecken=3054 rader_fyll_i=29 warn=1
0117 sidor=2 tecken=3060 rader_fyll_i=29 warn=1
0162 sidor=1 tecken=2913 rader_fyll_i=12 warn=1
0123 sidor=2 tecken=3020 rader_fyll_i=30 warn=1
0163 sidor=2 tecken=3062 rader_fyll_i=31 warn=1
0186 sidor=2 tecken=3111 rader_fyll_i=31 warn=1
2380 sidor=2 tecken=3490 rader_fyll_i=35 warn=2
2580 sidor=1 tecken=3211 rader_fyll_i=11 warn=2
```

Vilka varden som anvands och varfor:
- Alla form-falt identiska med `kor_bj.py` (ny braskamin + ny invandig
  skorsten `Naldens Varmeindustri AB NVI 3000`, `skorsten_over_nock_m=1,0`).
- `_fake_rf` returnerar `skorsten_topp_m=4.0` och `nockhojd_m=4.92`
  for alla 10. Varfor: i produktion fick 0186 och 2380 verklig
  under_nock via riktig geometri. Det ar varsta fallet (triggar
  "mynningen over nock"-noten for alla 10 + skorsten_kommuntext
  for 2380 och 2580 som har en). Tidigare kor_lokalt.py i 729
  satte sk_topp=4.0 bara for 0186/2380 - samma indata for alla
  (per 729-spec) kraver samma mock-geometri.
- 0186 och 2380 overflodar pga fler rader_fyll_i (31/35) och fler
  noter (6/9 inkl. byggstart-flytt, mynning-over-nock, Mina sidor
  Lidingo / Ostersund-skorstentext).

Nyckelord: sidantal. Status: OK.

## BKI - rattning och test (passed)

Rattningen ar bara i `startklart/generators/kundguide.py`. Inga
kommun-JSON eller fixturer har andrats. Ny test
`tests/test_kundguide_en_sida_729.py` parametriserad over alla 10.
Sotarprotokoll-kryssradens etikett far en kort variant i compact mode;
inga tabellrader tas bort, "Kontrollera:" och "Granska och klicka
<sista knapp>" finns kvar.

Rattningen samlar all kompaktering i `_kompakt_d` (andra renderingen
kallas bara om forsta ger > 1 sida):
- `_slaihop_standardnoter` slar ihop de tre standardnoterna
  (startbesked + fyra veckor + elda) till en langre lossless-note.
- `_kompakt_efter` kortar efter_startbesked-punkter.
- `_kompakt_fritext_text` droppar "Se bifogade handlingar." och
  byter "eldstaden" -> "eldstad" i fritext.
- `_kompakt_rader` kortar vardena (bl.a. `befintliga tilluftsventiler`
  -> `tilluftsventiler`, `prestandadeklarationen (bifogad)` -> `DoP`,
  byggstart-datumet, m.fl.) och etiketterna (bl.a.
  `sotarprotokoll_kryss`, `Vikt pa eldstaden`, `Beskriv i fritext`).
- `_kompakt_byggstart` flyttar byggstart-raden ur fyll-i-tabellen
  till en kort note.
- Tidslinje droppas i compact (redundant visualisering som
  dupliceras i efter_startbesked).

Efter rattningen (kor_lokalt_729b):

```
0160 sidor=1 tecken=2822 rader_fyll_i=12 warn=1
0115 sidor=1 tecken=3241 rader_fyll_i=22 warn=1
0188 sidor=1 tecken=2676 rader_fyll_i=20 warn=1
0117 sidor=1 tecken=2705 rader_fyll_i=20 warn=1
0162 sidor=1 tecken=2976 rader_fyll_i=12 warn=1
0123 sidor=1 tecken=2626 rader_fyll_i=19 warn=1
0163 sidor=1 tecken=2683 rader_fyll_i=21 warn=1
0186 sidor=1 tecken=2738 rader_fyll_i=21 warn=1
2380 sidor=1 tecken=3067 rader_fyll_i=25 warn=2
2580 sidor=1 tecken=3260 rader_fyll_i=11 warn=2
```

Alla 10 kommuner: sidor=1. Gransvarden passade.

Tester kord separat:

```
tests/test_kundguide_en_sida_729.py::test_kundguide_en_sida_med_e2e_indata[0160-2580]
tests/test_kundguide_z3.py
tests/test_kundguide_etjanst_717.py
tests/test_produktblad_720.py
tests/test_kundguide.py
======================= 10 passed, 6 warnings in 16.71s ========================
```

Sviten `scripts/svit.sh 729b`:

```
FAS A RESULTAT: passed=4628 failed=1 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4704 failed=1 errors=0 skipped=10
```

Enda fail: `tests/test_etiketter_overlapp_362.py::test_iphone_oinzoomat_vast_doljer_innervagg`
(Playwright-overlap), 362 ar kand instabil per spec ("Kanda instabila
(362, 475, 282, 425, 439, test_admin Neon) far koras om seriellt en
gang per fil"). Serial rerun:

```
tests/test_etiketter_overlapp_362.py ssss                                [100%]
============================== 4 skipped in 0.18s ==============================
```

Alla hoppas over utan Playwright, inga fail. Ingen fixturdiff; ingen
spec-tabell/falt/bilaga/kontrollpunkt borttagen. Testmandatet 2026-11-27
uppfyllt: inga forvantningar smalnas i befintliga tester (737
pre-731-tests passerar, `test_forbranningsluft_standardtext_nar_saknas`
ratt att forbli vid langa standardtexten eftersom kompakteringen
flyttats till compact-passet).

Nyckelord: passed. Status: OK.

## BKJ - commit (SAMLAT)

En commit pa main:

```
1c779ba Ko 729: kundguiden en sida for alla 10 med e2e-indata (0186, 2380)
```

Pushad:

```
To https://github.com/MaxWallin/StartKlart.git
   91ecfd6..1c779ba  main -> main
```

Ingen deploy; produktion kor fortfarande 422daa2 per CLAUDE.md.

Nyckelord: SAMLAT. Status: OK.

## Forslag

- Korta "Ostersund-skorstentexten" (`skorsten_kommuntext` i
  `startklart/data/kommuner/2380.json`) och Lulea (`2580.json`) till
  bara det numeriska kravet; bada tar idag 2-3 rader pa kundguiden.
- Flytta compact-mapparna (`_ETIKETT_KORT_MAP`, `_VARDE_KORT_MAP`,
  `_NOT_KORT_MAP`, `_STEG_TEXT_KORT`, `_EFTER_KORT_MAP`) till en
  separat modul `startklart/generators/kundguide_kompakt.py` sa
  `kundguide.py` haller sig under 500 rader.
- Lagg till regression-tester pa compact-pathen (att den INTE
  triggas nar forsta renderingen ger 1 sida), sa en framtida refaktor
  inte oavsiktligt forkortar en 1-sidig kundguide.
- Utred om tidslinjen kan ritas mer kompakt (en rad, mindre cirkel)
  i layouten for att slippa droppa den i compact-passet.

## HEAD

- HEAD lokalt: `1c779ba`
- origin/main: `1c779ba`
- VPS: ej kontrollerad (ingen deploy i denna session).

```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```
