# Kort granskning session 269

## COMMITS
98dc47b docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-24T15:34:56Z exit=1 python3 scripts/kontrollera_integritet.py
- 2026-10-24T15:37:45Z exit=1 mkdir -p output/korningar/269

## SVITEN
- 2026-10-24T15:21:30Z  2624 passed, 5 skipped, 59 warnings in 1789.01s (0:29:49)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## SJ — förkontroll
## SK — deploy
## SL — kontroll i fem kommuner
## SM — montörsflödet stängt
## SN — dokumenten
## SO — avslut

## FORSLAG
1. **Rätta `scripts/baslinje.py` CLI**: granskning rapporterar återkommande `error: unrecognized arguments: <sha>` när användaren gör `baslinje.py <sha>` istället för `--deploy-fran <sha>`. En kort felförklaring minskar brus i framtida fallna-listor. Nytta: färre falsk-fall; risk: trivial.
2. **Fånga Playwright+Chrome-fel tidigare**: samma symtom (preflight timeout) i session 261/262/269 trots `docs/ref/chrome_nat_mac.md`. Ett `preflight.py` som förlängs till 60 s eller testar fler varianter (b `channel='chrome'` utan args enligt session 262:s resultat `200`) kan ge användbar signal före SL. Nytta: SL körs oftare; risk: dölja verkliga nätproblem om timeout bara ökas.
3. **Datakvalitet i produktregistret**: integritetskontrollen hittar 48 rader med `rokror_diameter_mm` + flagga `endast_ytterdiameter` som är kvarvarande sedan tidigare sessioner. Ett rensningspass (utan `--apply` i första vändan) kan föreslås i egen prompt. Nytta: tydlig RESULTAT: 0 FEL i granskningslogg; risk: datafält tolkning kräver Max OK före skrivande.
