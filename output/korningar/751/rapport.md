# 751 - Avslutsrapport

Spec: /Users/max/StartKlart/output/spec/751_mejlpaket_fasB.md (2343 bytes - OK)
Mall: output/spec/mall_mejl_ostersund_2026-11-24.txt

## BMT - paket (nyckelord: paket)

Status: OK

Metod: TestClient + mockad Lantmateriet-klient (pilotklart.py:_setup_lm). Fastighet LAHALL 12:9 (Max hus i Taby, samma som Ostersundspaketet 2026-11-24). Produkt Contura 510 Style, invandig rokkanal, atgard=installation. Skriptet som anvandes: output/korningar/751/generera.py (ny fil under output/korningar/751/; inga andringar i kod/tester/config/data).

Ra utdata ur output/korningar/751/generering.log:

```
Generering 751 - exempelpaket per Fas B-kommun
Fastighet: LAHALL 12:9 (mock LM); Produkt: Contura 510 Style


=== 0184 Solna ===
HTTP: 200
  kundguide.pdf  50211 bytes
  1_Situationsplan.pdf  19386 bytes
  2_Planritning.pdf  37432 bytes
  3_Fasadritning.pdf  1355 bytes
  4_Kontrollplan.pdf  44344 bytes
  5_Prestandadeklaration_eldstad.pdf  1355 bytes
Total: 154083 bytes (0.15 MB)
PDF-sökning efter namn/adress:
  kundguide.pdf: innehaller "lahall"
  1_Situationsplan.pdf: innehaller "lahall"
  2_Planritning.pdf: innehaller "lahall"
  4_Kontrollplan.pdf: innehaller "lahall"

=== 0380 Uppsala ===
HTTP: 200
  kundguide.pdf  49739 bytes
  1_Situationsplan.pdf  19658 bytes
  2_Planritning.pdf  38505 bytes
  3_Fasadritning.pdf  1355 bytes
  4_Kontrollplan.pdf  44346 bytes
  5_Prestandadeklaration_eldstad.pdf  1355 bytes
Total: 154958 bytes (0.15 MB)
PDF-sökning efter namn/adress:
  kundguide.pdf: innehaller "max"
  kundguide.pdf: innehaller "lahall"
  1_Situationsplan.pdf: innehaller "lahall"
  2_Planritning.pdf: innehaller "lahall"
  4_Kontrollplan.pdf: innehaller "lahall"

=== 0183 Sundbyberg ===
HTTP: 200
  kundguide.pdf  51668 bytes
  1_Situationsplan.pdf  19761 bytes
  2_Planritning.pdf  38082 bytes
  3_Fasadritning.pdf  1355 bytes
  4_Kontrollplan.pdf  44348 bytes
  5_Prestandadeklaration_eldstad.pdf  1355 bytes
Total: 156569 bytes (0.15 MB)
PDF-sökning efter namn/adress:
  kundguide.pdf: innehaller "max"
  kundguide.pdf: innehaller "lahall"
  1_Situationsplan.pdf: innehaller "lahall"
  2_Planritning.pdf: innehaller "lahall"
  4_Kontrollplan.pdf: innehaller "lahall"

=== 0139 Upplands-Bro ===
HTTP: 200
  kundguide.pdf  50164 bytes
  1_Planritning.pdf  38944 bytes
  2_Fasadritning.pdf  1355 bytes
  3_Situationsplan.pdf  19868 bytes
  4_Kontrollplan.pdf  44348 bytes
  5_Prestandadeklaration_eldstad.pdf  1355 bytes
Total: 156034 bytes (0.15 MB)
PDF-sökning efter namn/adress:
  kundguide.pdf: innehaller "max"
  kundguide.pdf: innehaller "lahall"
  1_Planritning.pdf: innehaller "lahall"
  3_Situationsplan.pdf: innehaller "lahall"
  4_Kontrollplan.pdf: innehaller "lahall"

=== 0187 Vaxholm ===
HTTP: 200
  kundguide.pdf  50929 bytes
  1_Fasadritning.pdf  1355 bytes
  2_Kontrollplan.pdf  44347 bytes
  3_Planritning.pdf  38255 bytes
  4_Prestandadeklaration_eldstad.pdf  1355 bytes
  5_Situationsplan.pdf  19787 bytes
Total: 156028 bytes (0.15 MB)
PDF-sökning efter namn/adress:
  kundguide.pdf: innehaller "max"
  kundguide.pdf: innehaller "lahall"
  2_Kontrollplan.pdf: innehaller "lahall"
  3_Planritning.pdf: innehaller "lahall"
  5_Situationsplan.pdf: innehaller "lahall"

=== 0191 Sigtuna ===
HTTP: 200
  kundguide.pdf  50706 bytes
  1_Situationsplan.pdf  19396 bytes
  2_Planritning.pdf  37973 bytes
  3_Fasadritning.pdf  1355 bytes
  4_Prestandadeklaration_eldstad.pdf  1355 bytes
  5_Kontrollplan.pdf  44346 bytes
Total: 155131 bytes (0.15 MB)
PDF-sökning efter namn/adress:
  kundguide.pdf: innehaller "max"
  kundguide.pdf: innehaller "lahall"
  1_Situationsplan.pdf: innehaller "lahall"
  2_Planritning.pdf: innehaller "lahall"
  5_Kontrollplan.pdf: innehaller "lahall"

=== 0114 Upplands Väsby ===
HTTP: 200
  kundguide.pdf  54042 bytes
  1_Fasadritning.pdf  1355 bytes
  2_Planritning.pdf  39548 bytes
  3_Situationsplan.pdf  20224 bytes
  4_Kontrollplan.pdf  44349 bytes
  5_Prestandadeklaration_eldstad.pdf  1355 bytes
Total: 160873 bytes (0.15 MB)
Saknade bilagor (kommunkrav ej uppfyllda):
  - Sektionsritning (id=sektionsritning)
PDF-sökning efter namn/adress:
  kundguide.pdf: innehaller "lahall"
  2_Planritning.pdf: innehaller "lahall"
  3_Situationsplan.pdf: innehaller "lahall"
  4_Kontrollplan.pdf: innehaller "lahall"
```

Alla 7 kommuner HTTP 200. Total per kommun 0.15 MB (<< 20 MB per spec).

Kommunkrav som paketet saknar:
- 0184 Solna: inga (Kontrollplan krav uppfyllt).
- 0380 Uppsala: inga (Kontrollplan-falt valfri; Fasadritning krav uppfyllt).
- 0183 Sundbyberg: inga.
- 0139 Upplands-Bro: inga (Kontrollplan och Prestandadeklaration krav uppfyllda).
- 0187 Vaxholm: inga.
- 0191 Sigtuna: inga (Kontrollplan lags under Prestandadeklaration; Planritning krav uppfyllt).
- 0114 Upplands Vasby: **Sektionsritning saknas** (kand_lucka: sektionsritning och gavelfasad genereras ej av StartKlart, pilotklart.py:335).

PDF-sokning med pypdf efter agarnamn/adress: endast fastighetsbeteckningen "LAHALL" (forvantad - fastigheten ar Max hus LAHALL 12:9) och ordet "max" i kundguiden som en del av "Max 40 MB per fil" (Uppsala-noten). Inga agarnamn eller gatuadresser.

Spec-fraga ("Gar det inte att generera med annan kommuns profil an fastighetens"): det **gick** med mock-metoden. LM-anropen i routes/eldstad.py (_hamta_fastighet_c, _near_c, _within_c, _granspunkter_c, _ortofoto_c pa rader 57-120) mockades via pilotklart.py:_setup_lm sa fastigheten LAHALL 12:9 kombinerades med kommun_kod=0184/0380/0183/0139/0187/0191/0114 utan att LM slog upp fastigheten pa riktigt. Utan mock skulle `find_fastighet_by_beteckning` behova rakt kommun_kod.

## BMU - mejltext (nyckelord: mejltext)

Status: OK

Fil per kommun: output/korningar/751/<kod>/mejl.txt. Mallen (output/spec/mall_mejl_ostersund_2026-11-24.txt) anpassades per kommun:
- Kommunspecifika bilagerubriker ur profilen (startklart/data/kommuner/<kod>.json faelt eldstad.bilagor._ordning + etikett).
- Stycket om kontrollplan ersatt per kommun (Ostersunds sotarprotokoll-stycke borttaget).
- Bilagelistan = filerna i mappen (inkl. sortering 1-5).
- BFS 2024:7 4 kap. 16 § behall ordagrant. Max ton, signatur och sakpastaenden behallna.
- Inga nya regelpastaenden utan kalla.

Ra utdata ur `wc -c` pa alla mejl.txt (via bash scripts/k.sh):

```
    3207 /Users/max/StartKlart/output/korningar/751/0184/mejl.txt
    3382 /Users/max/StartKlart/output/korningar/751/0380/mejl.txt
    3311 /Users/max/StartKlart/output/korningar/751/0183/mejl.txt
    3357 /Users/max/StartKlart/output/korningar/751/0139/mejl.txt
    3323 /Users/max/StartKlart/output/korningar/751/0187/mejl.txt
    3341 /Users/max/StartKlart/output/korningar/751/0191/mejl.txt
    3572 /Users/max/StartKlart/output/korningar/751/0114/mejl.txt
   23493 total
```

Mottagare per kommun: Till: SAKNAS for alla 7 kommuner (ej i config/kommun_register.csv eller profil 2026-12-02; Claude slar upp). `grep -E "^(0184|0380|0183|0139|0187|0191|0114)," /Users/max/StartKlart/config/kommun_register.csv` visade kolumnerna etjanst_url, webbplats och etjanst_domaner, men ingen e-postkolumn. Profilerna i startklart/data/kommuner/<kod>.json saknar e-postfalt. Ingen kalla hittades i kartlaggning_<kod>_2026-12-01 heller.

## Forslag

- Lagg till faelt "allman_epost_bygglov" i startklart/data/kommuner/<kod>.json - nytta: automatisk mottagaradress; risk: ingen (frivilligt falt). 7 Fas B-kommuner och 11 Fas A-kommuner saknar detta.
- Producera gavelfasad och sektionsritning till 0114 Upplands Vasby - nytta: stanger kand_lucka i scripts/pilotklart.py:335; risk: nya layouter behover testas.
- Flagga `profil_fastighet_pa_mock` i /api/generate/eldstad - nytta: exempelpaket per kommun utan LM live; risk: oka testytan i routen.

## HEAD main, origin/main, git status (VPS ej kontrollerad)

Ra utdata ur `git rev-parse HEAD; git rev-parse origin/main; git status` (via bash scripts/k.sh):

```
fac9d6cabec819e18c4e588972e9dbaf27c13902
fac9d6cabec819e18c4e588972e9dbaf27c13902
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```
