# Kort granskning session 200

## COMMITS
259b303 docs(session200): utredning vikt saknas for eldstader

## FALLNA KOMMANDON
- 2026-10-19T12:01:43Z exit=2 python3 scripts/baslinje.py
- 2026-10-19T12:13:04Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## HX - BASLINJE och gren
## HY - utredningen
## HZ - avslut

## FORSLAG
1. **Vikt för piloten är inte blockerande** - ingen av de 72 produkterna
används utanför pilotkommunerna (0160/0162/0117/0115/0188) på ett sätt
som gör konstruktionshandling tvingande, så länge resultatsidan bara
visar vikt när den finns. Status: avvakta beslut.
2. **Skördningsturen (B2 Contura 36 rader)** är billigast att åtgärda:
kör `scripts/skorda_anvisning.py` mot `www.contura.eu` under en
session, parsa med `startklart/dop/anvisning.py`, låt resultatet
bli nya rader i `inbox/dop/contura_anvisning5.jsonl`. Många av de 36
kommer att hamna i B1 (flera_varden) efter skördningen.
3. **Jøtul 12 rader** - `scripts/hamta_saknad_vikt.py` har en
`_jotul_produktsida_vikt`-sökväg som läser produktsidan JSON direkt;
kräver att `www.jotul.com` + `documents.jotulgroup.com` läggs till i
`config/playwright_origins_bas.txt` (robots.txt kollas automatiskt).
4. **EN 15250-kakelugnar (10 rader)** är ett eget spår - Contura
publicerar inte installationsanvisning som PDF för dem. Antingen
hämta vikt från produktbladet eller sätt en varning i registret
`tung_typ=true` för EN 15250 utan vikt.
