# Session 517 — Kartlaggning: NVI 3000 T450 -> visningsnamn 'NVI 3000' och vad 'NVI 3000 T450 Combi' ar (Max B-NVI-namn Godkanns 2026-11-13 08:3x). Bara lasning. Ingen skrivning till Neon/R2, ingen kodandring, ingen deploy.

Bakgrund: DoP DOPSE-T450-CPR-265403 (sha256 106d6639...43a6) har rubriken 'PRESTANDADEKLARATION NVI 3000', modell 'NVI3000: T450 - N1 - D - Vm - L50080 - G50'. T450 ar temperaturklassen. Max: skorstenen ska heta 'NVI 3000'. Registret har tva verifierade rader: 5d2268ef-... 'NVI 3000 T450' och d9236cd2-... 'NVI 3000 T450 Combi' (samma DoP-nr; Combi flaggad i 489b). For NVI 2000 finns en egen 'NVI 2000 COMBI'-DoP (output/dop/dryrun_502.md).

Las om den har filen efter varje kontextsammanfattning. Rapportera under ACJ, ACK, exakt de och inga andra. Resultat i output/kartlaggning_517/resultat.md.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Mot Neon bara SELECT. Ingen fil i startklart/, static/, data/, tests/, scripts/ andras. Webb: bara nvi.se (lasning, ingen inloggning).

## ACJ — Combi och namn i registret
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). SELECT for bada NVI-raderna: id, modell, status, specs (hela), rokror_diameter_mm, kalla_falt, och deras rader i dokument (typ, sha256, storlek, url/nyckel). Ar Combi-radens DoP samma dokument (sha256) som T450:s? Finns pa nvi.se en DoP eller produktsida for 'NVI 3000 Combi' (sok i nvi.se:s fil- och produktsidor; redovisa URL:er och rubriker)? Slutsats: (1) Combi ar en egen NVI 3000-produkt med egen DoP, (2) Combi saknar egen DoP (rad pa fel kalla), eller (3) oklart — med kallor.
Nyckelord: Combi.

## ACK — var namnet anvands + forslag
grep -rn 'NVI 3000 T450' i startklart/ static/ tests/ scripts/ data/ docs/ (inte output/): lista fil:rad. Hur bildas visningsnamnet i listan (modell-kolumnen eller specs)? Vilka tester, e2e-skript och handlingar (kundguide, kontrollplan, fasadritningens not) visar modellnamnet? Forslag till datasession 518: exakt UPDATE (dry-run-format som 490e: fore/efter per kolumn, fore.json for aterstallning), vilka tester som maste byta forvantat namn (exakta filnamn och rader), och om Combi ska foljas at enligt ACJ. Ingen andring gors.
Nyckelord: UPDATE.
Avslut: inga commits i repot. granska.py --session 517 --bas <HEAD fran ACJ> sist; rapporten aven till output/korningar/517/rapport.md. Skriv ordet granska.
