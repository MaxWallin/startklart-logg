# Session 639b — Deploy av 638 + 638b (skydd del C1)

## BAR — forkontroll

**STOPP:** git log V..HEAD innehaller commits som varken har '638' i meddelandet eller borjar med 'docs:'.

V = `be4811d` (serverns HEAD, en 'docs:'-commit direkt efter aadd9ec).

```
$ bash scripts/k.sh ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
be4811d
```

aadd9ec..V innehaller bara 'docs:' (OK enligt bakgrundsregeln):
```
$ bash scripts/k.sh git log --oneline aadd9ec..be4811d
be4811d docs: uppdatera CLAUDE.md och STATUS.md
```

V..HEAD visar sex commits, varav tva INTE matchar '638'/'docs:':
```
$ bash scripts/k.sh git log --oneline be4811d..HEAD
402a4cd Tester 227/228 foljer rivningsreglerna till servern (638b)   # OK (638b)
e973f4e 638 BAN: test for rivningens klassning                        # OK (638)
5858d39 638 BAM: rivningens klassning till servern (/api/...)         # OK (638)
e471808 638 BAL: facit for _rvRakna + fixture (84 kombinationer)      # OK (638)
0299511 Skordare 637b: ett lankhopp                                   # AVVIKELSE: 637b, ej 638/docs:
a73f437 Skordare 637: 11/11 + bilagerubriker                          # AVVIKELSE: 637, ej 638/docs:
```

Forvantat (per spec): varje commit i V..HEAD har '638' eller borjar med 'docs:'.
Fick: 2 commits (0299511, a73f437) matchar inte. Spec-utfall: STOPP.

638b/rapport.md sista icke-tomma raderna innehaller 'SAMLAT' (OK):
```
$ bash scripts/k.sh tail -3 /Users/max/StartKlart/output/korningar/638b/rapport.md
VPS ej kontrollerad.

SAMLAT
```

git diff --stat V..HEAD mot skyddade sokvagar: tom (OK):
```
$ bash scripts/k.sh git diff --stat be4811d..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/
(tom)
```

Sviten (bash scripts/svit.sh 639): EJ KORD (STOPP triggad fore sviten; ingen anledning att kora den nar deploy inte kan ske).

Separata grona tester: EJ KORDA (STOPP fore sviten).

Nyckelord 'passed': EJ UPPFYLLT (sviten ej kord).

Status BAR: STOPP (V..HEAD innehaller 637/637b-commits som ej ar '638' eller 'docs:'; specen tillater bara de tva).

## BAS — deploy

EJ KORD (STOPP i BAR; inga ytterligare SSH-anrop mot servern utover den icke-skrivande HEAD-lasning som V kravs fran).

Nyckelord 'migrations': EJ UPPFYLLT.

## BAT — kontroll efter deploy

EJ KORD (STOPP i BAR).

Nyckelord 'e2e_prod_639': EJ UPPFYLLT.

## BAU — dokumenten

EJ KORD (STOPP i BAR; ingen deploy att dokumentera).

Nyckelord 'COMMITS': EJ UPPFYLLT.

## BAV — avslut

Granska korda, port 8000 fri.

```
$ bash scripts/k.sh lsof -ti:8000 -sTCP:LISTEN
(ingen utdata; port 8000 fri)
```

Nyckelord 'granska': se granska-korningen nedan.

## Forslag

- Lagg till en forhandscheck i specfiler som laser git log aadd9ec..HEAD och bekraftar att alla commits matchar specens motsner (t.ex. '638'/'docs:'), sa att ett sent 637-stopp fangas forre sessionen startar. Nytta: STOPP syns i promptgenereringen. Risk: ingen kand.
- Alternativt: tillat 'Skordare'-prefix for commits om Max vill att skordar-sessioner ska rida med pa ordinarie deploys. Nytta: farre stopp. Risk: spec blir mindre strikt.

## HEAD

- HEAD lokalt : 402a4cd
- origin/main : 402a4cd
- VPS         : be4811d (last fran BAS kommando #1 fore STOPP; inget git pull kort)
