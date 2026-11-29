# Regelgranskning 563 — baslinjepost i kanda_forekomster.json

Underlag: data/regler/_sparrar/kanda_forekomster.json (ny post for fasadritning.py:1704)
Kallor: docs/regler/kallor/ (metadata last 2026-11-18)
Regelandring godkand: _kanda_forekomster (ingen ny regel — enbart baslinje for sparr 434)

| Pastaende | Utfall | Kalla (fil:rad) | Kommentar |
| --- | --- | --- | --- |
| "NVI-hojd" ar ratt beteckning for hojdkravet aven for utanpaliggande skorsten | RATT | data/regler/skorstenshojd_nvi3000.json:4-15, 38-42 | Regelfamiljen heter NVI 3000 (status facit). Samma fil har avsnitt `utanfor_fasad` som behandlar skorsten placerad utanfor fasaden under samma NVI-regelverk. |
| Ingen konkurrerande beteckning for utanpaliggande skorsten finns i kallorna | RATT | docs/regler/kallor/ (grep pa "NVI" ger bara falska traffar i EU 305/2011) | Inga motstridiga formuleringar hittade i boverket_pbl_skorsten.html, boverket_eldstad.html eller kommunala sidor. |
| Posten ligger efter rad-671-posten for fasadritning.py och antal gick 81 -> 82 | RATT | data/regler/_sparrar/kanda_forekomster.json:19, 105-110 | Post inlagd korrekt pa rad 105-110, antal uppdaterat pa rad 19. |
| Kalltextens alder <= 183 dagar | RATT | docs/regler/kallor/kallor_metadata.json (boverket_pbl_skorsten hamtad 2026-11-06) | 12 dagar gammal, val inom fonstret. |

## Sammanfattning
Baslinjeposten ser korrekt ut. "NVI-hojd" ar den beteckning som regelfamiljen NVI 3000 anvander
for hojdkravet, och samma dokument tacker aven fallet med skorsten utanfor fasaden/utanpaliggande.
Ingenting i docs/regler/kallor/ eller data/regler/ motsager att felmeddelandet i
startklart/generators/fasadritning.py:1704 fortsatter heta "NVI-hojd". Ingen ny regel, inga
andringar i docs/regler eller i befintliga regelfiler behovs.
