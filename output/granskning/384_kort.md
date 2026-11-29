# Kort granskning session 384

## COMMITS
0cd1642 docs(session384): kartlaggning rokror faktaruta

## FALLNA KOMMANDON
- 2026-11-04T08:48:06Z exit=1 ls output/kartlaggning_384/
- 2026-11-04T08:49:58Z exit=1 python3 output/kartlaggning_384/select_rokror.py
- 2026-11-04T08:50:02Z exit=2 grep -E load_dotenv\|dotenv startklart/config/__init__.py startklart/config.py
- 2026-11-04T08:53:36Z exit=2 grep -lE rokror\|rökrör data/byggr/
- 2026-11-04T08:53:44Z exit=2 grep -lE rokror\|rökrör\|anslutningsstos startklart/data/byggr/
- 2026-11-04T08:54:11Z exit=2 grep -lE rokror_diameter_mm scripts/
- 2026-11-04T08:54:59Z exit=1 python3 -c import sys\,os\;sys.path.insert\(0\,os.getcwd\(\)\)\;import startklart.config\;from startklart.db import quer
- 2026-11-04T09:05:03Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## IE — kartlaggning
Status: OK.
## IF — avslut
Status: OK.

## FORSLAG
1. Session 385: `scripts/skriv_rokror_384.py --dry-run` → Max OK → `--apply --bekrafta N` for att lyfta 48 Contura (`endast_ytterdiameter` bort, `kalla_falt='Contura 2026-11-04'`) och satta `rokror_diameter_mm=150` for Contura-modeller utan diameter men med `stos_ytterdiameter_mm=150`. Nytta: Contura-beskedet 2026-11-04 blir riktig uppgift; risken sma eftersom skrivningen kraver `--bekrafta` + per-rad loggning.
2. Session 386: faktarutan far ny rad `R\u00f6kr\u00f6rsdiameter N mm` och sektionen `eld-rokror-wrap` visas bara nar vardet saknas eller manuellt lage ar aktivt. Tester per `Tillatna testandringar` i resultat-md:n. Nytta: enklare kundflode utan onodig fraga; risk: beror flera UI-tester (listade).
3. `kontrollera_integritet.py` kommer sannolikt att andras i 385 eftersom flaggan `endast_ytterdiameter` idag ger fel for de 48 Contura; nar flaggan tas bort borde den regeln fungera som den ska utan andring. Verifiera innan `--apply`.
