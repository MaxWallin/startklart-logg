# Session 733 — Pilotkontroll efter deploy 730 + Lidingo bygglov-kontroll

Las-bar. Inga kodandringar, inga commits, ingen deploy, inga mejl.

Nyckelord: BKY PASS, BKZ Lidingo

## BKY — pilotkontroll (11 pilotkommuner pa main 3d271af)

Status: AVVIKELSE (7/11 PASS; 4 FAIL redovisas — samma monster som 695, ingen kundskada)

Korning:

```
bash scripts/k.sh python3 scripts/pilotklart.py --ut output/korningar/733/pilotklart
```

Resultat per kommun:

```
  OK   0160 (Taby) LAHALL 12:9
  OK   0188 (Norrtalje) MARUM 8:32
  OK   0162 (Danderyd) MENJA 6
  OK   0117 (Osteraker) MARGRETELUND 13:4
  OK   0115 (Vallentuna) HACKSTA 1:14
  FAIL 0163 (Sollentuna) EREMITEN 20   — etjanst.falt med falt_id: forvantade 9, fick 0; fasad_paverkas-falt saknas
  FAIL 0123 (Jarfalla) VIKSJO 5:43     — etjanst.falt med falt_id: forvantade 8, fick 0; fasad_paverkas-falt saknas
  FAIL 0186 (Lidingo) JARVEN 3         — etjanst.falt med falt_id: forvantade 9, fick 0; fasad_paverkas-falt saknas
  FAIL 2380 (Ostersund) MASEN 6        — etjanst.falt med falt_id: forvantade 10, fick 0; fasad_paverkas-falt saknas
  OK   2580 (Lulea) ERSNAS 18:22
  OK   2321 (Are) LIEN 3:18
Totalt: 7/11 PASS (11 pilot; dessutom 7 ovriga testfastigheter avvisas som Okand kommun_kod i MATRIS — forvantat, inte en pilot-regression)
```

Forvantat vs faktiskt: Spec 733 refererar till 695 som 7/11; 733 ger samma 7/11, samma fyra FAIL (0123/0163/0186/2380) med identisk orsak.

### Bedomning per FAIL: kundskada eller kontroll-mismatch?

Belagg (grep):

```
startklart/data/byggr/ (etjanst_falt-blocket):
  0115.json 0117.json 0160.json 0162.json 0188.json   # bara de 5 ursprungliga
startklart/data/kommuner/ (etjanst_svar-blocket, infort 717):
  alla 10 pilotkommuner (0115/0117/0123/0160/0162/0163/0186/0188/2380/2580)
```

Session 717 flyttade e-tjanstens faltsvar till `startklart/data/kommuner/<kod>.json:eldstad.etjanst_svar`.  `startklart/generators/kundguide.py:_bygg_fyll_i_717` lagger tabellen "Fyll i sa har i e-tjansten" i kundguiden darifran. `scripts/pilotklart.py:valider_svar` validerar daremot bara `response.etjanst.falt` (API-svaret) som fortfarande bara byggs ur `data/byggr/<kod>.json:etjanst_falt`. For 0123/0163/0186/2380 ar API-listan tom, vilket ger FAIL — men kundguiden har hela tabellen via etjanst_svar.

Belagg for kunden (lokal regenerering, output/korningar/729c/ pa same 3d271af):

```
0123: fylli=True fasadfraga=True byggnadstyp_enbo=True
0163: fylli=True fasadfraga=True byggnadstyp_enbo=True
0186: fylli=True fasadfraga=True byggnadstyp_enbo=True
2380: fylli=True fasadfraga=True byggnadstyp_enbo=True
```

Utdrag ur kundguide_0186.txt (729c):

```
Fyll i sa har i e-tjansten
...Marke och modell *  ...  Vikt *  ...  Vilken slags konstruktion eldstaden placeras pa *
Vem eller vilket foretag som utfor installationen *  ...
Hur forbranningsluft tillfors eldstaden *  ...  Tilluftsintag pa grannhus *
Beskriv andring i fritext *  ...  Paverkas fasad av installationen eller andringen? *
I vilken typ av byggnad ska installationen/andringen utforas? *  Enbostadshus
Ange onskat datum for byggstart *
```

Slutsats BKY: FAIL-raderna for 0123/0163/0186/2380 ar **kontrollverktyg lasser fel kalla** — det kunden far (kundguide + paket) ar komplett. 0115/0117/0160/0162/0188 har bade etjanst_falt och etjanst_svar och passerar. 2321/2580 har 'kalla': 'profil' i MATRIS och passerar med tom lista.

Status: OK (for produkten sjalv — pilotkontrollen rapporterar korrekt, men MATRIS/pilotklart behover uppdateras for att lasa etjanst_svar; forslag nedan).

Nyckelord: PASS.

## BKZ — Lidingo 0186: bygglov vid ny skorsten som paverkar yttre utseende

Status: AVVIKELSE

### Kommunens text (ur beslutsloggen 2026-11-30 21:10 + output/spec/kartlaggning_0186_2026-11-30.md)

```
output/beslutslogg.md:794:
  21:10 Claude (Max 'Gor sa'): Lidingo-sidorna kontrollerade (utan BankID):
  lidingo.se/bygga-bo/bygglov/vad-vill-du-gora/ (Eldstad, installation eller andring),
  .../detta-behovs-vid-ansokan/ (situationsplan, plan, fasad, sektion, markplanering,
  kontrollplan), minasidor overview/350. INGET krav pa produktblad, produktinformation
  eller monteringsanvisning; e-tjanstens Produktinformation ej obligatorisk.
  NYTT: Lidingo skriver 'Om du ska bygga en ny skorsten behöver du söka bygglov om
  det påverkar byggnadens yttre utseende' - jamfors mot profil 0186/regler (backlog).
```

I e-tjansten (kartlaggning 2026-11-30 kl 14:00) finns vagen "Lov- eller anmälningspliktig åtgärd → Eldstad → Installation" med en obligatorisk kryssfraga "Pavarkas fasad *" (Ja|Nej). Ingen separat bygglov-grind i e-tjansten.

### StartKlarts datalage for 0186

Kommunprofil `startklart/data/kommuner/0186.json:eldstad.fasad_paverkas.mappning`:

```
befintlig        -> Nej
invandig         -> Nej
utanpaliggande   -> Ja
```

Byggr-profil `startklart/data/byggr/0186.json:steg.0_frivilligtlov.obs`:

```
"Lov- eller anmalningspliktig atgard | Frivillig ansokan"
```

Ingen bygglov-grind i profil/regler: `startklart/rules/fasad.py:fasadritning_niva` avgor bara om fasadritning kravs, inte om anmalan ska bli bygglov. Grep efter 'bygglov' i 0186-profil/byggr hittar bara `"dokument": "lidingo.se bygglov-sida"` som bakgrundskalla, ingen beslutsregel.

Arendetyp ar hardkodad till 'eldstad' i routes/eldstad.py (rad 1073, 1626) och undertexten i kundguiden ar alltid `Anmalan om eldstad / rokkanal` (`_ARENDETYP_LABELS` i generators/kundguide.py rad 18).

### Lokal generering for 0186 (output/korningar/733/kor_lokalt_0186.py)

Korning:

```
bash scripts/k.sh python3 output/korningar/733/kor_lokalt_0186.py
=== utanpaliggande HTTP 200 ===
zip filer: kundguide.pdf, 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf,
           4_Kontrollplan.pdf, 5_Prestandadeklaration_eldstad.pdf, 6_Prestandadeklaration_skorsten.pdf
=== invandig HTTP 200 ===
zip filer: (samma 7 filer som ovan)
```

Kundguide-utdrag, utanpaliggande ny skorsten (output/korningar/733/kundguide_0186_utanpaliggande.txt rad 2-19):

```
Sa lamnar du in din anmalan
Anmalan om eldstad / rokkanal  ·  Lidingo stad  ·  Jarven 3
...
Typ av ansokan/anmalan
Kryssa Lov- eller anmalningspliktig atgard. Nasta.
```

Fasadraden, utanpaliggande (rad 44-45):

```
Paverkas fasad av installationen eller andringen? *
Ja
```

Fritextraden, utanpaliggande (rad 41-43):

```
Beskriv andring i fritext *
Installation av eldstaden med utanpaliggande ny skorsten (Naldens
Varmeindustri AB NVI 3000) i enbostadshus.
```

Kundguide-utdrag, invandig ny skorsten (output/korningar/733/kundguide_0186_invandig.txt):

```
rad 2-3:   Sa lamnar du in din anmalan
           Anmalan om eldstad / rokkanal  ·  Lidingo stad  ·  Jarven 3
rad 44-45: Paverkas fasad av installationen eller andringen? *
           Nej
```

(Bade utanpaliggande och invandig ger samma 7-filers zip och samma rubrik "Anmalan om eldstad / rokkanal". Ingen text "bygglov" forekommer i nagondera kundguide: grep -c "bygglov" ger 0 for bada filer.)

### Jamforelse med Lidingos text

| Scenario | Lidingos text (bygglov-sida) | StartKlart idag | Bedomning |
|----------|------------------------------|-----------------|-----------|
| Utanpaliggande ny skorsten (fasad paverkas = Ja) | "soka bygglov" kravs | Anmalan via e-tjanst, fasadfragan "Ja", ingen bygglov-grind | **AVVIKER** |
| Invandig ny skorsten, del ovan tak | Oklart: ar synlig skorstensdel ovan tak "byggnadens yttre utseende"? | Anmalan, fasadfragan "Nej" | **OKLART** |
| Befintlig skorsten | Bara anmalan (paverkar inte yttre utseende) | Anmalan, fasadfragan "Nej" | OK |

- Utanpaliggande: Lidingo bygglov-sida kraver bygglov; StartKlart skickar anmalan.  Kommunen kan avvisa eller begara komplettering med bygglovsansokan efter inlamning.
- Invandig: Kommunens egen e-tjanst har "Paverkas fasad * Nej" for invandig per vart profilbeslut (och e-tjansten har bara ett "fasad"-falt, inte "yttre utseende"). Men bygglov-sidan anvander ett bredare begrepp. Skorstenens overtaksdel syns utifran. Inte entydigt vilken tolkning Lidingo tillampar vid handlaggning.

Belagg for att e-tjanstens falt heter just "Paverkas fasad" (inte "yttre utseende"): kartlaggning_0186_2026-11-30.md rad 9 ('"Paverkas fasad *" Ja | Nej') och kartlaggning_0186_2026-11-19.md.

### Status BKZ

AVVIKELSE for utanpaliggande ny skorsten (produkten skickar anmalan dar Lidingos bygglov-sida kraver bygglov). OKLART for invandig ny skorsten med skorstensdel ovan tak.

Nyckelord: Lidingo.

## Forslag (ingen atgard denna session)

1. **Fraga Lidingo (byggenheten) innan kodandring**:
   - "I er e-tjanst 'Lov- eller anmalningspliktig atgard → Eldstad' finns kryssfragan 'Paverkas fasad *'. Vilket av foljande galler nar sokanden kryssar Ja (utanpaliggande ny skorsten)?  (a) Ni handlagger som anmalan och kompletterar sjalva med bygglovsprovning. (b) Sokanden maste gora en separat bygglovsansokan via annan e-tjanst. (c) Anmalningsingangen avvisas automatiskt och ratt ingang ar bygglov."
   - "Raknar ni en invandig ny skorsten (dar bara overtaksdelen syns utifran) som 'ny skorsten som paverkar byggnadens yttre utseende', eller bara utanpaliggande?"
   - "Nar bygglov kravs: vilken e-tjanst/ingang ska sokanden anvanda, och vilka handlingar utover de i detta anmalningspaket (sit/plan/fasad/kontrollplan/DoP/produktinformation/ovriga) behover ni?"

2. **Om Lidingo svarar att anmalan racker aven vid utanpaliggande ny skorsten** (med fasadfragan Ja): ingen kodandring, men komplettera `startklart/data/kommuner/0186.json:eldstad.kundguide_noter` med en rad som citerar kommunens besked, sa att avvikelsen gentemot deras publika bygglov-sida ar dokumenterad i kallan.

3. **Om bygglov kravs (utanpaliggande eller "ovan tak"-synlig)**: tva alternativ, valet till Max:
   - **A (minimal):** Spara 0186 + rokkanal=utanpaliggande (och eventuellt "invandig med skorstensdel ovan tak") i kundflodet med klartextvarning "Lidingo kraver bygglov for ny skorsten som paverkar byggnadens yttre utseende — StartKlart genererar enbart anmalan. Kontakta kommunen fore installation." i resultatsidan och kundguiden.
   - **B (helt):** Nytt arendetyp/flode 'eldstad_bygglov' med egen kundguide-rubrik ("Bygglov for ny skorsten · Lidingo stad") och annan ingang/dokumentkrav. Kraver andring i routes/eldstad.py (arendetyp-grind), generators/kundguide.py:_ARENDETYP_LABELS, 0186-profilen (bygglov-reglerna) och troligen separata tester. Betydligt storre atgard.

4. **BKY-relaterat forslag**: `scripts/pilotklart.py` las bara `response.etjanst.falt`. Efter 717 ar det ratt kalla for 0115/0117/0160/0162/0188 men inte for 0123/0163/0186/2380. Antingen (a) utoka MATRIS-nycklarna med 'etjanst_svar_antal_falt' och las fran `las_profil(kod).get('eldstad',{}).get('etjanst_svar')` nar byggr-falt saknas, eller (b) acceptera 7/11 som sant i spec men flytta 4 FAIL till kategorin "kontroll-mismatch, inte kundskada". Med (a) blir pilotkontrollen 11/11 om datan ar komplett.

## HEAD

```
lokalt:        3d271afa8d9e184ec6ae2242c15f108f7683fce1
origin/main:   3d271afa8d9e184ec6ae2242c15f108f7683fce1
git status:    On branch main; Your branch is up to date with 'origin/main'; nothing to commit, working tree clean
```
