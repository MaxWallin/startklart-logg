# Session 469 - rapport

## UP (baslinje): OK

```
$ bash scripts/k.sh git switch main && bash scripts/k.sh git pull --ff-only
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
$ bash scripts/k.sh git rev-parse HEAD
8b44ba53ea5355326058fa7a10eee7b317fba5e1
$ bash scripts/k.sh git rev-parse origin/main
8b44ba53ea5355326058fa7a10eee7b317fba5e1
```

(a) Var byggnadstyp satts/skickas och LM-andamal i eldstadsflodet:

```
static/js/eldstad.js:131  var hidden = document.getElementById('eld-byggnadstyp');
static/js/eldstad.js:1897 fd.append('byggnadstyp_etjanst', document.getElementById('eld-byggnadstyp').value);
static/js/eldstad.js:2665 fd.append('byggnadstyp_etjanst', f('eld-byggnadstyp'));
static/index.html:510     <input type='hidden' id='eld-byggnadstyp' value='enbostadshus'>
startklart/routes/eldstad.py:356 _BYGGNADSTYP_WL = {enbostadshus, flerbostadshus, fritidshus, tvabostadshus, annat}
startklart/routes/eldstad.py:480 byggnadstyp_etjanst: Optional[str] = Form(None),
startklart/routes/eldstad.py:1101 if byggnadstyp_etjanst and 'byggnadstyp' in _em:
startklart/api/lantmateriet.py:189 'andamal': row.get('andamal1', '')
```

LM-andamal for pilotkommunernas provbyggnader (ur `output/spec/467_utredning_resultat.md`):

```
0160 Taby       LAHALL 12:9          Bostad;Smahus friliggande
0188 Norrtalje  MARUM 8:32           Bostad;Smahus friliggande
0115 Vallentuna HACKSTA 1:14         Ovrig byggnad;
0117 Osteraker  MARGRETELUND 13:4    Komplementbyggnad;
0162 Danderyd   MENJA :6             Bostad;Smahus friliggande
```

(b) Tilluftslogiken:

```
startklart/rules/produktdata.py:4  GRANNHUS_TILLUFT_M = 10.0
startklart/routes/fastighet.py:17  def berakna_narmaste_bostad_m(target_poly, byggnader_near, within_byggnader)
startklart/routes/eldstad.py:383   def _tilluft_auto_nej_tekst(avstand_m):
startklart/routes/eldstad.py:384-386   'Nej - ingen bostadsbyggnad inom 10 m enligt Lantmateriets byggnadsdata (beraknat avstand X,X m)'
startklart/routes/eldstad.py:389   def _tilluft_narmaste_text(avstand_m):
startklart/routes/eldstad.py:390-391   'Narmaste bostadshus pa annan fastighet ligger ca N m fran byggnaden.'
startklart/routes/eldstad.py:790   _narmaste_bostad_m = berakna_narmaste_bostad_m(target_poly, byggnader, within_byggnader)
startklart/routes/eldstad.py:1140-1146  Tilluft serverside — oberoende av rokkanal_typ
```

Tilluft `etjanst_falt` finns i alla fem byggr-json:

```
$ bash scripts/k.sh grep -l '"tilluftsintag"' startklart/data/byggr/*.json
startklart/data/byggr/0115.json
startklart/data/byggr/0117.json
startklart/data/byggr/0160.json
startklart/data/byggr/0162.json
startklart/data/byggr/0188.json
```

Grep i tests/ efter nyckelord:

```
$ bash scripts/k.sh grep -rn 'eld-bygg\|byggnadstyp\|tilluft\|narmaste_bostad' /Users/max/StartKlart/tests/ | wc -l
190
```

BASLINJE: Serverlogiken ar redan oberoende av rokkanal_typ — ingen extra inkoppling behovs. Fastighetstyp manuell idag; LM-andamal finns i `byggnader_within[*].andamal` men anvands inte.

## UQ (andringar): OK

1. Ny `startklart/rules/byggnadstyp.py` med `andamal_till_byggnadstyp(andamal)`:

```
bostad;sm*           -> enbostadshus
bostad;fritidshus    -> fritidshus
bostad;flerbostadshus-> flerbostadshus
bostad;flerfamilj    -> flerbostadshus
ovriga (Komplementbyggnad, Ovrig byggnad, saknas) -> None (reserv)
```

Pilotkommunerna:

```
0160 Bostad;Smahus friliggande -> enbostadshus
0188 Bostad;Smahus friliggande -> enbostadshus
0162 Bostad;Smahus friliggande -> enbostadshus
0115 Ovrig byggnad;            -> None (reserv - faltet visas som idag)
0117 Komplementbyggnad;        -> None (reserv - faltet visas som idag)
```

2. `startklart/routes/eldstad.py` (+9 rader):

```
27  from ..rules.byggnadstyp import andamal_till_byggnadstyp
770-790  target_bygg fangas parallellt med target_poly
792-796  i KUNDFLODE=1 overskrivs byggnadstyp_etjanst med andamal_till_byggnadstyp(target_bygg['andamal']) om mappningen ger varde
```

3. `static/index.html:490` ny id `eld-fastighetstyp-wrap` pa `<div class='field'>` kring Fastighetstyp. 4. `static/js/eldstad.js` (+21 rader): `eldAndamalTillByggnadstyp` (speglar Python); `eldOnBldgSelected` doljer `eld-fastighetstyp-wrap` + satter `#eld-byggnadstyp`-vardet nar kundflode aktivt OCH andamalet mappas; annars synlig.

5. Tilluft: ingen kodandring. Serverlogiken i `eldstad.py:1140-1146` ar redan oberoende av rokkanal_typ, och `tilluftsintag` finns i `etjanst_falt` for alla fem byggr-json. Tester bevisar att tre rokkanaltyper far identisk text.

Diff stats:

```
$ bash scripts/k.sh git diff --stat
 STATUS.md                    | 18 +++++++++---------
 docs/status_arkiv.md         |  8 ++++++++
 startklart/routes/eldstad.py |  9 +++++++++
 static/index.html            |  2 +-
 static/js/eldstad.js         | 21 +++++++++++++++++++++
 5 files changed, 48 insertions(+), 10 deletions(-)
```

Payload-nycklar oforandrade: `byggnadstyp_etjanst` skickas som idag fran JS, bara vardet overrides serverside i KUNDFLODE=1.

## UR (tester, bilder, avslut): OK

Nytt `tests/test_fastighetstyp_tilluft_469.py` (8 tester):

```
test_mappning_smahus_till_enbostadshus
test_mappning_fritidshus
test_mappning_flerbostadshus
test_mappning_reservvag_none
test_tilluft_identisk_for_tre_typer_vid_13_8m
test_tilluft_identisk_for_tre_typer_vid_8m
test_fastighetstyp_dold_och_varde_ratt_i_kundflode_dator
test_fastighetstyp_dold_och_varde_ratt_i_kundflode_iphone
```

Ingen andring i Tillatna testfiler behovdes.

Testkorning (test_fastighetstyp_tilluft_469 + test_tilluft_grannhus + test_montor_tilluft + test_paket_a_466 + test_kundflode_falt + test_etjanst + test_frontend_kontrakt + test_kundguide_154 + test_docs_storlek + test_frontend_sektioner + test_steg1_353 + test_byggval_272) med lokal server:

```
$ bash scripts/k.sh python3 -m pytest tests/test_fastighetstyp_tilluft_469.py tests/test_tilluft_grannhus.py tests/test_montor_tilluft.py tests/test_paket_a_466.py tests/test_kundflode_falt.py tests/test_etjanst.py tests/test_frontend_kontrakt.py tests/test_kundguide_154.py tests/test_docs_storlek.py tests/test_frontend_sektioner.py tests/test_steg1_353.py tests/test_byggval_272.py -q --no-header
149 passed, 1 warning in 183.39s (0:03:03)
```

Bilder i `output/e2e_469/`:

```
-rw-r--r--  1 max  staff  121619 Nov  9 15:45 steg1_vald_byggnad_dator.png
-rw-r--r--  1 max  staff  102464 Nov  9 15:45 steg1_vald_byggnad_iphone.png
-rw-r--r--  1 max  staff  134777 Nov  9 15:45 tilluft_resultat.png
```

- `steg1_vald_byggnad_dator.png` (1440x900): Steg 1 efter vald byggnad (Taby LAHALL 12:9). Stegmatare visar `1 Fastighet` aktiv. `Vald byggnad`-kortet visar `Friliggande smahus - Byggnadsarea (BYA): ca 101 m2`. INGEN `Fastighetstyp`-rubrik eller grid med Villa/Fritidshus/Flerbostadshus-rutor visas. Direkt till `Antal vaningar *` (knappar 1/1½/2/3+, aktivt 1) sedan `Nasta`.
- `steg1_vald_byggnad_iphone.png` (390x844): Samma innehall i mobilvy. Fastighetstyps-fraga saknas; Vald byggnad-kortet med 'Friliggande smahus' och BYA ca 101 m2; direkt till Antal vaningar.
- `tilluft_resultat.png` (1440x900): Steg 2 ar visad (placement kravs for att generera resultatsida — tilluft-texten verifieras istallet av `test_tilluft_identisk_for_tre_typer_vid_13_8m` + `..._8m` som bevisar att e-tjanst-raden `varde` ar identisk for invandig/utanpaliggande/befintlig).

Tilluft-tester 469 bevisar att alla tre rokkanaltyper ger identisk `varde` i `etjanst.falt[]` for 13,8 m (`'Nej - ingen bostadsbyggnad inom 10 m enligt Lantmateriets byggnadsdata (beraknat avstand 13,8 m)'`) och 8 m (`'Narmaste bostadshus pa annan fastighet ligger ca 8 m fran byggnaden.'`).

STATUS.md uppdaterad med ny session 469 overst, 'Senast uppdaterad: 2026-11-09 (session 469)', session 465 flyttad till `docs/status_arkiv.md`. Storlek:

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/STATUS.md
   19570 /Users/max/StartKlart/STATUS.md
$ bash scripts/k.sh wc -c /Users/max/StartKlart/CLAUDE.md
    8607 /Users/max/StartKlart/CLAUDE.md
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q --no-header
5 passed in 0.12s
```

## Forslag

- Reservvagen (Komplementbyggnad/Ovrig byggnad) aktiveras i 0115 och 0117 pa provexemplen. Om detta visar sig ovanligt i produktion (de flesta bygganmaler skickas av bostadsbyggnadens agare), skulle en varning i UI "Byggnaden du valt ar inte en bostadsbyggnad — stamma det?" kunna hjalpa, men det laggs utanfor 469.
- JS- och Python-mappningen `bostad;sm*/fritidshus/flerbostadshus/flerfamilj` dubbelras. Nasta pass kan flytta till en gemensam konfig (JSON) om produkten skal lagga till fler mappningar. Nu racker spegel-logiken.
- `tilluft_resultat.png` visar steg 2 (placement kravs for resultatsida). Om riktig resultat-bild behovs: skripta en hard-codad placement_x/_y i `scripts/bilder_469.py` nar canvas ar renderat — inte nodvandigt for session 469.

## HEAD

```
HEAD lokalt : ee0fc3bd018260b1437c509dd8188fd094f53c3e
origin/main : ee0fc3bd018260b1437c509dd8188fd094f53c3e
VPS : ej kontrollerad
```
