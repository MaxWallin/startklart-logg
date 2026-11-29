# Kort granskning session 312

## COMMITS
c9b7c46 feat(session312): sparren fangar mv, absoluta sokvagar och python -m mot tests/

## FALLNA KOMMANDON
- 2026-10-28T20:44:06Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN -n -P

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_hook_utokad_312.py (ny)

## BORTTAGNA ELLER SKIPPADE
- bash: bash scripts/k.sh git commit -m "$(cat <<'EOF'
feat(session312): sparren fangar mv, absoluta sokvagar och python -m mot 

## STATUS PER BETECKNING
## YW — gren och baslinje
Status: OK.
## YX — utoka sparren
Status: OK.
## YY — tester och avslut
Status: OK.

## FORSLAG
- Latta pa testspraket for `_RE_WRITES`-regexerna och faktorisera dem till samma `_samla_hits`-vag som den utokade sparren, sa att hela bash-sparren gar via ett enda tokenbaserat sakt. Fordel: en kalla for intent + fil; mindre risk for att nasta backlog-fall faller mellan tva kodvagar.
- Lagga till `python -c "open('<abs>/tests/...', 'w')"` i den utokade sparren (idag kravs relativ `tests/`-strang i citatet). Nytta: tacker inbyggda Python-skrivningar med absoluta sokvagar. Risk: fler falska positiva om `tests/`-liknande strangar forekommer i textdata.
- Lagga till `>&` och `|&` i `_SUBKMD_SEP` samt tacka `2>`/`&>` mot tests/. Nytta: fler redirect-former. Risk: liten, kraver fa testfall.
