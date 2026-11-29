# Rapport 694 - Forberedelse inloggad kartlaggning

Beteckningar enligt specmall: BGU (inventering), BGV (testfastigheter), BGW (SAMLAT).

Spec: output/spec/694_forberedelse_inloggad.md (2029 bytes).
Ko 693: PAGAR + KLAR fanns => sessionen kortes.

---

## BGU - inventering av de 11 (nyckelord: inventering)

Pilotkontroll kord lokalt mot /api/generate/eldstad med TestClient + mockad LM-klient
(scripts/pilotklart.py, utdata i output/korningar/694/pilotklart/):

```
$ bash scripts/k.sh python3 /Users/max/StartKlart/scripts/pilotklart.py --ut /Users/max/StartKlart/output/korningar/694/pilotklart
Kor kontroll for 11 kommuner...
  v 0160 (Taby) LAHALL 12:9
  v 0188 (Norrtalje) MARUM 8:32
  v 0162 (Danderyd) MENJA 6
  v 0117 (Osteraker) MARGRETELUND 13:4
  v 0115 (Vallentuna) HACKSTA 1:14
  x 0163 (0163) EREMITEN 20
      Okand kommun_kod i MATRIS: 0163
  x 0123 (0123) VIKSJO 5:43
      Okand kommun_kod i MATRIS: 0123
  x 0186 (0186) JARVEN 3
      Okand kommun_kod i MATRIS: 0186
  x 2380 (2380) MASEN 6
      Okand kommun_kod i MATRIS: 2380
  x 2580 (2580) ERSNAS 18:22
      Okand kommun_kod i MATRIS: 2580
  x 2321 (2321) LIEN 3:18
      Okand kommun_kod i MATRIS: 2321

Totalt: 5/11 PASS
```

Kartlaggningsfilerna och deras sista rad (dar kartlaggningen stannade):

```
output/spec/kartlaggning_0115_2026-10-15.md  'Resten av eldstadsflodet ar kartlagt sedan tidigare (0115.json).'  (stannade steg 3 av val-av-atgard)
output/spec/kartlaggning_0117_2026-10-15.md  'Stannade pa steg 28 av 38. Steg 29-38 (granska/skicka) ej kartlagda.'
output/spec/kartlaggning_0123_2026-11-19.md  'Stannade har.' efter sokande (steg 8)
output/spec/kartlaggning_0160_...            SAKNAS (ingen fil hittad)
output/spec/kartlaggning_0162_2026-10-15.md  'Stannade pa 71 %.' (sokandesidan)
output/spec/kartlaggning_0163_2026-11-19.md  'Stannade pa 73 %.' (sokandesidan)
output/spec/kartlaggning_0186_2026-11-19.md  'Stannade har.' (sokandesidan)
output/spec/kartlaggning_0188_2026-10-15.md  'Stannade pa steg 8 (73 %). Inget sparat med Spara, inget skickat.'
output/spec/kartlaggning_2321_2026-11-23.md  blankett-kommun, 'Testfastighet (Max 2026-11-23): ARE LIEN 3:18.'
output/spec/kartlaggning_2380_2026-11-19.md  'Stannade pa 73 %.'
output/spec/kartlaggning_2580_2026-11-19.md  'Stannade pa steg 6 (Planritning obligatorisk, inget laddades upp).'
```

Testfastigheter (config/testfastigheter.csv): alla 11 har en rad (max godkand).
Kundguide: genereras dynamiskt via startklart/generators/kundguide.py ur
startklart/data/kommuner/<kod>.json - ingen per-kommun fil.

Inventering - "helt klar" krav 1-4 enligt plan_kartlaggning_inloggad.md:

| Kod | Namn | Niva | 1.Kartl | 2.Profil/guide | 3.Pilot | 4.Testf | Kvar inloggat | Kvar utan Max |
|---|---|---|---|---|---|---|---|---|
| 0115 | Vallentuna | 3 | del | ok | PASS | ja | steg 4-15 (eldstad) + granska/skicka | - |
| 0117 | Osteraker | 3 | del | ok | PASS | ja | steg 29-38 (granska/skicka) | - |
| 0123 | Jarfalla | 2 | del | ok | FAIL | ja | granska/skicka | lagg till 0123 i pilotklart MATRIS |
| 0160 | Taby | 3 | SAKNAS | ok | PASS | ja | HELA kartlaggningen (ingen kartlaggningsfil) | - |
| 0162 | Danderyd | 3 | del | ok | PASS | ja | granska/skicka (fran 71%) | - |
| 0163 | Sollentuna | 2 | del | ok | FAIL | ja | granska/skicka (fran 73%) | lagg till 0163 i MATRIS |
| 0186 | Lidingo | 2 | del | ok | FAIL | ja | sokande + granska/skicka | lagg till 0186 i MATRIS |
| 0188 | Norrtalje | 3 | del | ok | PASS | ja | granska/skicka (fran 73%) | - |
| 2321 | Are | 2 | blankett | ok | FAIL | ja (BankID) | inskicks-e-post verifieras (PDF-texten trasig) | lagg till 2321 i MATRIS |
| 2380 | Ostersund | 2 | del | ok | FAIL | ja | granska/skicka (fran 73%) | lagg till 2380 i MATRIS + skorstenshojd-beslut |
| 2580 | Lulea | 2 | del | ok | FAIL | ja | steg 6-8 planritning+granska+signera | lagg till 2580 i MATRIS + skala/text-beslut |

Status: OK

---

## BGV - testfastigheter for 7 nya (nyckelord: testfastigheter)

Fastighetssokning gjord lokalt via produktens Lantmateriet-modul
(startklart/api/lantmateriet.py: download_fastighetsindelning + download_byggnader;
filtrerat pa andamal1 innehaller 'Smahus friliggande', verifierat att fastigheten
innehaller exakt en smahus-byggnad; enbart objekttyp='fastighetsomrade' -
samfalligheter/tomtratter bortfiltrerade).

Script: output/korningar/694/bgv_testfastigheter.py. Logg: output/kartlaggning_694/testfastigheter_logg.txt.

```
$ bash scripts/k.sh python3 /Users/max/StartKlart/output/korningar/694/bgv_testfastigheter.py
== 0191 ==  fi fastighetsomrade=9302, smahus friliggande=6193
    MARSTA 1:46 | Bostad | BYA 88.0 m^2
    SJUDARGARDEN 1:102 | Bostad | BYA 185.8 m^2
== 0139 ==  fi fastighetsomrade=7169, smahus friliggande=4511
    BRO PRASTGARD 5:6 | Bostad | BYA 135.7 m^2
    FINNSTA 1:232 | Bostad | BYA 128.5 m^2
== 0184 ==  fi fastighetsomrade=2489, smahus friliggande=869
    HAGA 3:1 | Bostad | BYA 125.2 m^2
    PRASTKRAGEN 2 | Bostad | BYA 64.5 m^2
== 0183 ==  fi fastighetsomrade=2305, smahus friliggande=1080
    LOVSANGAREN 6 | Bostad | BYA 111.6 m^2
    KLARBARET 5 | Bostad | BYA 115.6 m^2
== 0114 ==  fi fastighetsomrade=7201, smahus friliggande=3275
    GRIMSTA 5:754 | Bostad | BYA 69.6 m^2
    GRIMSTA 26:6 | Bostad | BYA 159.6 m^2
== 0187 ==  fi fastighetsomrade=5267, smahus friliggande=4043
    SKARPO 1:86 | Bostad | BYA 133.9 m^2
    RINDO 3:102 | Bostad | BYA 78.1 m^2
== 0380 ==  fi fastighetsomrade=46329, smahus friliggande=32336
    EDSHAMMAR 7:1 | Bostad | BYA 185.3 m^2
    STORVRETA 56:2 | Bostad | BYA 125.1 m^2
LM-anrop (nya nedladdningar): 14 (<40, inom spec)
CSV -> /Users/max/StartKlart/output/kartlaggning_694/testfastigheter_forslag.csv
14 rader totalt
```

Adress: LM GPKG-byggnader saknar adressfalt (bara objektidentitet, objekttyp,
byggnadsnamn, husnummer, huvudbyggnad, andamal1-5). Adresskolumnen lamnas tom i
CSV. Byggnadstyp = objekttyp fran byggnadslagret (Bostad).

Inga agaruppgifter hamtade eller skrivna. config/testfastigheter.csv roddes ej.
LM-anrop totalt 14 av max 40.

Status: OK

---

## BGW - rangordning (nyckelord: SAMLAT)

SCB PxWeb API:

```
BO0104T04 - "Antal lagenheter efter region, hustyp och upplatelseform" (1990-2025)
  URL: https://api.scb.se/OV0104/v1/doris/sv/ssd/START/BO/BO0104/BO0104D/BO0104T04
  Val: Hustyp=SMAHUS, Tid=2025 (senaste), Upplatelseform=all (summerat)
  Svar: 290 kommuner

BefolkningCKM - "Folkmangden efter region, civilstand, alder och kon" (2025)
  URL: https://api.scb.se/OV0104/v1/doris/sv/ssd/START/BE/BE0101/BE0101A/BefolkningCKM
  Val: Civilstand=SC, Alder=TotSA, Kon=TotSa, ContentsCode=000007ME, Tid=2025
  Svar: 290 kommuner
```

Script: output/korningar/694/bgw_rangordning.py. Logg: output/kartlaggning_694/rangordning_logg.txt.

```
$ bash scripts/k.sh python3 /Users/max/StartKlart/output/korningar/694/bgw_rangordning.py
685: 290 kommuner
BO0104T04: senaste ar = 2025, kommuner = 290
BO0104T04 svar: 290 kommuner med data
BefolkningCKM: senaste ar = 2025
BefolkningCKM svar: 290 kommuner med data
Unik kodmangd: 290
CSV -> /Users/max/StartKlart/output/kartlaggning_694/rangordning.csv
Rader: 271
BO0104T04 ar=2025, BefolkningCKM ar=2025
Topp 5 smahus:
  1480 Goteborg - smahus=54778, folk=613278
  1280 Malmo - smahus=28201, folk=367924
  0580 Linkoping - smahus=27164, folk=168714
  0680 Jonkoping - smahus=26150, folk=148152
  1880 Orebro - smahus=25992, folk=160687
```

Exkluderade koder: 0180 (Stockholm) + 11 pilot (0115,0117,0123,0160,0162,0163,0186,
0188,2321,2380,2580) + 7 nya (0191,0139,0184,0183,0114,0187,0380) = 19 totalt.
Forvantat 290 - 19 = 271 rader. Faktiskt: 271 rader. OK.

niva1_kandidat_685 = (plattform != 'okand' och eldstadsspecifik=True) ur
output/kartlaggning_685/<kod>.json (120 av 290 totalt, matchar rapport.md i 685).

Status: OK

---

## HEAD lokalt / origin / status

```
$ bash scripts/k.sh git log -1 --format='%H %s'
28aafad5cd5e49dd1806d8f5d51a52fa9c6e319d Ko 689: A-matt mats fran oklampad placering

$ bash scripts/k.sh git rev-parse origin/main
f75f165fbed2208eb0e0b7ff8bf022be0d9258eb

$ bash scripts/k.sh git status
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)
nothing to commit, working tree clean
```

Lokal main ligger 1 commit fore origin (28aafad > f75f165). Enligt spec: ror
inte git.

VPS: ej kontrollerad (spec: inget mot servern).

---

## Forslag

1. Kortaste vag till 11/11 PASS i pilotklart utan Max: lagg 0123, 0163, 0186,
   2321, 2380, 2580 i scripts/pilotklart.py:MATRIS. Bygger pa kartlaggningarna
   som redan finns (fasad_rokkanal_typer, bilagor_n_falt kan las ur
   startklart/data/kommuner/<kod>.json). Fas A2 enligt plan.
2. 0160 Taby saknar kartlaggningsfil. Tabys e-tjanst (service.taby.se) ar nivab3
   enligt profilen men ingen kartlaggning dokumenterad. Overvag en snabb
   inloggad session dar innan kvallsplaneringen.
3. Topp i rangordningen: storstader Goteborg/Malmo/Linkoping saknar plattform
   och eldstadssida i 685-data. Om fokus ar mall-aterbruk i Sokigo-gruppen
   lonar det sig att bortrensa storstader manuellt och gora Kungsbacka 1384
   (25k smahus, sokigo_byggr, niva1-kandidat, eldstadssida) till mall for
   Sokigo-storstader istallet.
4. Testfastigheter utan adress: adress finns inte i LM-byggnadslagret. Vid
   behov kan adress hamtas ur LM Belagenhetsadress GPKG eller konstateras via
   kartdata innan kartlaggningens BankID-login.
