# Rapport 712 - Hela sviten pa ko-servern (startklart-ko, 37.27.46.167)

## BIL - forkontroll
Status: STOPP (hook sparrade serverkommandot)

Fas 1 (serverkommando BIL) kordes exakt enligt prompten, men hooken sparrade anropet pa Macen innan ssh gick ivag:

```
$ bash scripts/k.sh ssh ko@37.27.46.167 'git -C /home/ko/StartKlart rev-parse --short HEAD; pgrep -af uvicorn || echo ingen-uvicorn; ls -la /tmp/startklart_svit.pid 2>&1; nproc'
SPARR: starta servern med bash scripts/server.sh start
(exit 1)
```

Orsak: kommandot innehaller strangen `pgrep -af uvicorn`, vilket matchar k.sh:s sparr mot direkt uvicorn-hantering/start av server. Sparren kan inte kringgas enligt CLAUDE.md ("Nekas ett verktyg: ga aldrig runt det via bash eller python - STOPP och redovisa") och promptens regel ("Sparrar hooken ett av dem: STOPP och redovisa"). Ingen alternativ formulering (t.ex. utan pgrep) provades eftersom prompten kraver ordagranna serverkommandon.

HEAD pa servern: EJ KORD (BIL sparrad).

Fas 2 (Macens svittid ur tidigare rapporter): SVIT RESULTAT=passed 4588/0 finns i bade 699 och 691, men total tid i minuter anges inte uttryckligen. Status: okand.

```
output/korningar/699/rapport.md: SVIT RESULTAT: passed=4588 failed=0 errors=0 skipped=10 (ingen total svittid angiven)
output/korningar/691/rapport.md: SVIT RESULTAT: passed=4588 failed=0 errors=0 skipped=10 (ingen total svittid angiven)
```

Nyckelord: 8648e8f (Macens HEAD matchar; serverns HEAD ej avlast).

## BIM - sviten pa servern
Status: EJ KORD (BIL sparrad, forkontroll ej slutford).

Serverkommando BIM-start, BIM-status och vantesekvensen med `bash scripts/k.sh sleep 120` kordes inte.

Nyckelord SVIT RESULTAT: EJ KORD.

## BIN - felanalys och avslut
Status: EJ KORD (BIM ej kord).

Serverkommandon BIN-fel och BIN-stad kordes inte. Ingen bedomning om servern kan ersatta Macen kan ges eftersom sviten inte har gatt.

Nyckelord SAMLAT: EJ KORD.

## Forslag
- Mjuka upp k.sh-sparren sa att den tillater `pgrep -af uvicorn` nar det ingar i ett ssh-anrop (motsvarar inte en lokal server-start). Alternativt: byt BIL-kommandot i specmallen till en variant som inte triggar sparren, t.ex. `pgrep -af '^uvicorn\\b'` eller flytta pgrep inuti ssh-argument utan att den synliga raden pa Macen innehaller strangen.
- Om ko-sviten ska koras i framtida sessioner behover BIL-kommandot i prompten andras sa att hooken slapper igenom det; alternativt ge sessionen uttryckligt undantag.

---

HEAD main pa Macen: 8648e8f
HEAD pa servern: EJ AVLAST (BIL sparrad)
git status pa Macen: ren
VPS ej kontrollerad.
