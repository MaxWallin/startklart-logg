# Rapport 755 - Taktackningsmaterial pa gavelfasaden + regelpost kommunkrav_0114_eldstad

## BNJ - regelpost + falt — STOPP

Hooken `scripts/hooks/sparra_kommando.py` blockerar skapande av regelfilerna (ra utdata ur Write-verktyget, aterloggad via scripts/k.sh):

```
SPARR: regelfil far inte andras utan "Regelandring godkand: <id>" i prompten: docs/regler/kommunkrav_0114_eldstad.md
SPARR: regelfil far inte andras utan "Regelandring godkand: <id>" i prompten: data/regler/kommunkrav_0114_eldstad.json
```

Sessionens prompt innehaller inte den exakta frasen `Regeländring godkänd: kommunkrav_0114_eldstad`. CLAUDE.md regel 434 krav: "Andring i regler-mappar kraver 'Regeländring godkänd: <id>'." Prompten namner ocksa uttryckligen: "Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP." Darfor avbroten utan att forsoka ga runt sparren via bash/python eller andra skrivvagar.

Nyckelord `taktackning`: ej inarbetat (STOPP innan falt/JSON skapades).

Status: STOPP (hook-sparren pa regelfil, prompt saknar godkannandefras)

## BNK - ritning — EJ KORD

Beroende av BNJ (behover ritmotoranpassning + regelpost). Ingen mock korde. Nyckelord `gavel`: ej inarbetat.

Status: EJ KORD (foljd av STOPP i BNJ)

## BNL - tester, commit — EJ KORD

Beroende av BNJ och BNK. Ingen svit, inget commit, ingen push. Nyckelord `SAMLAT`: ej inarbetat.

Status: EJ KORD (foljd av STOPP i BNJ)

## HEAD / git status

Lokalt HEAD:
```
88ba5cb626400605dab829ef87281018590b878e
```

origin/main:
```
88ba5cb626400605dab829ef87281018590b878e
```

git status:
```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

VPS och startklart-ko ej kontrollerade (enligt prompt: "VPS och startklart-ko ej kontrollerade").

## Forslag

- Max kor om 755 med frasen `Regeländring godkänd: kommunkrav_0114_eldstad` i prompten. Hooken slapper da igenom bada regelfilerna (regel JSON + docs/regler/.md).
- Alternativt: lagg till `_sparrar/undantag.json`-post om regeln ska rullas som utkast, men det motverkar spec (status facit).
- Granskningsfil `output/granskning_regel/755.md` finns och har redan avstamt kriterier (vitlista for val, Annat skrivs ut via fritext, ingen 0114-varning eftersom 0114 ej valbar).
