# Kort granskning session 508

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-12T13:33:47Z exit=2 bash scripts/baslinje.py
- 2026-11-12T14:11:12Z exit=1 python3 /Users/max/StartKlart/scripts/kontrollera_integritet.py

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AAP — forkontroll
Status: STOPP.
## AAQ — deploy
Status: EJ KÖRD (STOPP i AAP, specens stopp-regel (4)). Nyckelord migrations: EJ KÖRD, inga serverkommandon körda.
## AAR — kontroll efter deploy
Status: EJ KÖRD (STOPP i AAP). Nyckelord e2e_prod_508: EJ KÖRD, ingen katalog under output/e2e_prod_508/ skapad.
## AAS — dokumenten
Status: EJ KÖRD (STOPP i AAP). Nyckelord COMMITS: EJ KÖRD, ingen docs-commit, ingen push.
## AAT — avslut
Status: OK.

## FORSLAG
1. **test_rattning_416 behover uppdateras efter 501:s nya tva-bladsformat** - `kommun.count() == 1` ar en tvingande spec fran ett-bladiga format; den borde lattas till `>= 1` eller kraver separat per-blad-granskning. `Vagg 2,70 m` har bytts till `Takfot 2,70 m` i den nya fasadritningen. Testuppdateringar kraver Maxs godkannande (teständring). Nytta: deploy av 499-507 blir mojlig. Risk: testet blir mindre strikt.
2. **Playwright-flakiness i test_byggval_272, test_karta_byggnader_255, test_skorstenar_ofiltrerade_500** - `wait_for_function: Timeout 10000ms` indikerar tidsgraps-problem i CI-korning. Forslag: hoj timeout till 20 s eller lagg `pytest-rerunfailures` for Playwright-tester. Nytta: fardre falska STOPP i sviten. Risk: doljer verkliga regressioner.
3. **svit.sh borde skriva varje fallet test till separat fil** for att underlatta omkorning. Idag maste varje fallen testfil extraheras manuellt fran /tmp/svit_<NNN>.log. Nytta: automatiserad omkorning. Risk: inget stort.
