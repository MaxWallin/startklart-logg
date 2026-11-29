# Kort granskning session 680

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-28T09:08:03Z exit=1 which npx node docker
- 2026-11-28T09:09:40Z exit=1 ls -la /tmp/svit_680.log /Users/max/StartKlart/output/svit_680/

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BFF - Dockerfile och lokal minifiering
Status: OK
## BFG - svit med minifierade filer
Status: STOPP (orsak: failed=78 vida over kanda instabila 362/475/463/355/532)
## BFH - tester och commit
Status: EJ KORD (orsak: BFG STOPP, svitens misslyckande forhindrar commit)

## FORSLAG
1. Testbasen har 78 enhetstester som verifierar JS-beteende via raa strangsokningar i static/js/*.js (id:'...', var-namn, funktionskropp mellan '\n}\n'). For att minifiering ska fungera maste dessa tester antingen (a) kora mot en separat obearbetad kallkatalog (t.ex. src/js) som bundlas till static/js vid bygge, eller (b) skrivas om att assertera observerbart beteende (funktionsexport, tolkning med esprima/node --check, Playwright) i stallet for kallkodsstrangar. Alternativ (a) ar minst invasivt: lagga src/js (obearbetad) + static/js (byggd eller kopia), och peka om testerna till src/js. Detta kraver en egen spec.
2. esbuild utan --bundle och utan --format bevarar visserligen toppnivasymboler, men normaliserar citattecken och slar ihop var-statements - vilket spechen antog inte skedde. Specen bor forst uppdateras att antingen (i) exkludera kallstrang-tester ur sviten (t.ex. via @pytest.mark.kallkod + --ignore), eller (ii) adressera testbasen enligt punkt 1 innan minifiering kan ingridas i produktionsflodet.
3. Alternativt kan esbuild --minify-syntax hoppas over (bara --minify-whitespace), vilket bevarar quotes och var-statements men ger mindre vinst. Behover testas pa nytt.
