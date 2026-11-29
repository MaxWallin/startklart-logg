# Session 551 — svit.sh/server.sh: vack Neon fore uvicorn (550 STOPP: PoolTimeout 8 s, Neon kallstart ~39 s). Pa main. Ingen deploy, ingen produktionskod.

Underlag: output/korningar/550/rapport.md (Forslag 1 och 3). Rapportera under AHO, AHP, exakt de och inga andra. Las om den har filen efter varje kontextsammanfattning.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Inga mejl.
- Tillatna andringar: scripts/svit.sh, scripts/server.sh, ny scripts/vack_neon.py. startklart/ (all produktionskod), tests/, data/regler och docs/regler rors inte.
- HELA SVITEN KORS INTE.

## AHO — uppvarmning
Krav output/ko/550 har KLAR eller AVBRUTEN. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).
1. scripts/vack_neon.py: oppnar EN direkt psycopg-anslutning med samma DSN som appen (las den som appen gor, skriv aldrig ut den), connect_timeout 60 s, SELECT 1; upp till 3 forsok med 10 s paus. Skriver 'NEON VAKEN <sekunder>' eller 'NEON SVARAR INTE' och exit 1.
2. scripts/server.sh start och scripts/svit.sh (fore varje serverstart, fas A och B) kor vack_neon.py forst. Exit 1: 'SVIT STOPP: Neon svarar inte' direkt (ingen pytest).
3. Prov: bash scripts/k.sh python3 scripts/vack_neon.py (visa raden), bash scripts/server.sh start KUNDFLODE=1 + curl /health 200 + stop. Kor tests/test_cacheversion_519.py och tests/test_matpunkt_546.py mot servern som rokprov: 0 failed.
Commit + push main. STATUS.md '## Session 551 (2026-11-16) — Neon-uppvarmning i svit.sh' overst, under 20000 byte; test_docs_storlek.
Nyckelord: NEON VAKEN.

## AHP — avslut
spegla_docs.py. Servern stoppad. granska.py --session 551 --bas <HEAD fran AHO, 40 tecken> sist; rapporten aven till output/korningar/551/rapport.md. Sista raden i rapporten exakt 'SAMLAT: OK' om AHO och AHP ar Status: OK, annars 'SAMLAT: STOPP'. Skriv ordet granska.
Nyckelord: granska.
