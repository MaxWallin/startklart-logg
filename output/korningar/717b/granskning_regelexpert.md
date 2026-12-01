# Regelgranskning 717b (regelexpert)

Underlag: output/spec/717b_kundguide_rattning.md (kundguide.py, 2380.json)
Datum: 2026-11-30

| Pastaende | Utfall | Kalla (fil:rad) | Kommentar |
| --- | --- | --- | --- |
| Fritextmall "Installation av <tillverkare modell> med <skorstenstyp (+ rokkanal marke)> i <byggnadstyp>. Se bifogade handlingar." | RATT | startklart/generators/kundguide.py:122-137 | Aterger bara fakta ur formular/produktval. Inget regelbrott mot `docs/regler/kallor/` - ingen kalla kraver viss ordalydelse. |
| "Kontrollera: Via befintliga tilluftsventiler i rummet" (forbranningsluft utan data) | RATT | startklart/generators/kundguide.py:158-159 | Prefixet "Kontrollera:" markerar forslag, inte fakta/regel. MSBFS 2014:6 (`docs/regler/kallor/msbfs_2014_6.txt:488`) namner tillforsel av forbranningsluft men foreskriver inte svarsalternativ. |
| "Kontrollera: Nej, inga kanda tilluftsintag i narheten" (tilluft_grannar utan data) | RATT | startklart/generators/kundguide.py:160-162 | Inga regelkallor i `docs/regler/kallor/` eller `data/regler/` reglerar svaret (bekraftat `output/spec/467_utredning_resultat.md:40`). "Kontrollera:" tydliggor att det ar forslag. |
| "Se prestandadeklarationen (bifogad)" endast nar `dokument['dop_eldstad']` finns | RATT | startklart/generators/kundguide.py:144, 163-164 | `har_dop_eldstad` styr grenen; faktisk DoP kravs for raden. Stod for DoP som kalla: `docs/regler/kallor/eu_305_2011.txt:728-730` (tillverkarens prestandadeklaration). |
| 2380-etikett "Om det finns nagra tilluftsintag pa grannhus som kan storas av roken *" | RATT | startklart/data/kommuner/2380.json:170; kartlaggning `output/spec/kartlaggning_2380_2026-11-19.md:15` | Etiketten atergav ordagrant fran BankID-kartlaggningen 2026-11-19. |
| Tabellhuvud "Svara sa har" och stegtext "Fyll i falten sa har:" | EJ I KALLA | startklart/generators/kundguide.py:200, 316 | Rent UI-sprak, inget regelkrav beror formuleringen. Ingen konflikt. |

Sammanfattning: Alla sakringspunkter haller. Inga andringar behovs.
