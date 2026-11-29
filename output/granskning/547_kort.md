# Kort granskning session 547

## COMMITS
(inga)

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AGW — forkontroll (STOPP)
## AGX — deploy (EJ KORD)
EJ KORD. Orsak: AGW STOPP → inga serverkommandon fick koras.
## AGY — kontroll efter deploy (EJ KORD)
EJ KORD. Orsak: AGW STOPP → ingen deploy, ingen kontroll.
## AGZ — dokumenten (EJ KORD)
EJ KORD. Orsak: AGW STOPP → ingen docs-commit eller `git pull` mot VPS fick koras (inga ssh utover AGX/AGZ-kommandona i prompten).
## AHA — avslut (OK)

## FORSLAG
1. **Slutfor 546 forst.** 546 lamnade `SAMLAT: STOPP` med Forslag 1-3 i rapporten (kaskaderande testandringar efter matpunkts-rattning). Innan 547-deploy: kor en 546b/547-foruppgift som genomfor Alternativ A fran 546 Forslag 1 (uppdatera `tests/test_not_under_nock_496.py` for `skorsten_over_nock_m` och PDF-etiketterna), commiter atgarden, far gron svit och SAMLAT: OK i rapporten. Forst darefter har 547 en meningsfull HEAD att deploya.
2. **Spec-forbattring:** Lagg till ett konkret precheck-kommando i AGW: `bash scripts/k.sh tail -n 1 output/korningar/<N-1>/rapport.md` som verifierar `SAMLAT: OK`. Gor det till forsta AGW-steget — minskar risken att 547 startar deployberedskap mot en bas som inte existerar.
3. **DEPLOY_GODKAND-sprak:** DEPLOY_GODKAND for session 547 (tid 2026-11-15T17:15:52Z) skrevs innan 546-rapporten blev SAMLAT: STOPP (2026-11-15T18:3x). Overvag att kedja DEPLOY_GODKAND till en specifik baskommit i textinnehall + hook som verifierar att basens rapport ar OK — darav kan en DEPLOY_GODKAND automatiskt "falla" vid STOPP i baskorningen.
4. **Tydliggora i 546 Forslag 3 (fran 546-rapporten):** Lagg till `grep -rn 'skorsten_over_nock_m == '` + `grep -rn 'under nock X,YY m (se not 1)'` i 546b-specens forsta steg sa att kaskad-testerna hittas innan "Tillatna testandringar" fryses.
