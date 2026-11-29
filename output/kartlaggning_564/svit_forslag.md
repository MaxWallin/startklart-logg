# Forslag: Playwright-fas i scripts/svit.sh

Datum: 2026-11-19 (nattsession 564, AKG).
Grund: output/kartlaggning_557/resultat.md visade 440 passed / 0 failed over 5x4 seriella varv for test_steg3_355.py, test_etiketter_overlapp_362.py, test_fasad_forhandsvisning_463.py och test_skorsten_nock_475.py. Fallen intraffar bara nar sviten kors i sin helhet, inte isolerat.

scripts/svit.sh ANDRAS INTE i natt 564 (deploy 562d kor sviten i morgon). Detta ar forslag, exakt diff nedan.

## Idag i scripts/svit.sh

- Fas A: pytest -n 4 --dist=loadfile pa `tests/` minus KF-filer (listade i scripts/svit_kundflode.txt). Kors mot servern som startats fore sviten.
- Fas B1: KF-filer utom tests/test_samtidighet_476.py, pytest -n 4 --dist=loadfile mot server omstartad med KUNDFLODE=1.
- Fas B2: tests/test_samtidighet_476.py seriellt (-p no:xdist, sedan 488).
- SVIT RESULTAT summerar P/F/E/S fran A, B1 och B2. STOPP vid `ST > 10` eller `FT > 0` eller `ET > 0`.

## Forslag: ny fas C (seriell, Playwright-canvas)

Playwright-canvasfilerna 355/362/463/475 flyttas ur fas A och korrs seriellt efter fas A/B. Kallor i fas A/B exkluderas (precis som test_samtidighet_476.py exkluderas idag ur fas B1).

### Exakt diff (forslag, inte applicerad)

```diff
--- a/scripts/svit.sh
+++ b/scripts/svit.sh
@@
 KF_LISTA_FIL='scripts/svit_kundflode.txt'
 KF_FILER=()
 if [ -f "$KF_LISTA_FIL" ]; then
     while IFS= read -r rad; do
         [ -z "$rad" ] && continue
         case "$rad" in \#*) continue;; esac
         KF_FILER+=("$rad")
     done < "$KF_LISTA_FIL"
 fi
+
+# Fas C: Playwright-canvas-filerna fran kartlaggning_557 (grona isolerat,
+# faller ibland i parallell svit). Kors seriellt efter fas B.
+PWC_FILER=(
+    tests/test_steg3_355.py
+    tests/test_etiketter_overlapp_362.py
+    tests/test_fasad_forhandsvisning_463.py
+    tests/test_skorsten_nock_475.py
+)
@@
 FAS_A_ARG="$FILER_IN"
 if [ -n "$SVIT_FILER" ]; then
     FAS_A_FILTRERAD=""
     for arg in $FAS_A_ARG; do
         exkludera=0
         for kf in "${KF_FILER[@]}"; do
             [ "$arg" = "$kf" ] && exkludera=1 && break
         done
+        for pf in "${PWC_FILER[@]}"; do
+            [ "$arg" = "$pf" ] && exkludera=1 && break
+        done
         [ "$exkludera" = 0 ] && FAS_A_FILTRERAD="$FAS_A_FILTRERAD $arg"
     done
     FAS_A_ARG=$(echo "$FAS_A_FILTRERAD" | sed -e 's/^ *//' -e 's/ *$//')
 fi
 for f in "${KF_FILER[@]}"; do
     FAS_A_ARG="$FAS_A_ARG --ignore=$f"
 done
+for f in "${PWC_FILER[@]}"; do
+    FAS_A_ARG="$FAS_A_ARG --ignore=$f"
+done
+
+# Bygg fas C: intersektion av SVIT_FILER och PWC, eller hela PWC om SVIT_FILER saknas.
+FAS_C_ARG=''
+if [ -z "$SVIT_FILER" ]; then
+    FAS_C_ARG="${PWC_FILER[*]}"
+else
+    for f in "${PWC_FILER[@]}"; do
+        case " $SVIT_FILER " in
+            *" $f "*) FAS_C_ARG="$FAS_C_ARG $f" ;;
+        esac
+    done
+fi
@@
-' _ "$FAS_A_ARG" "$FAS_B_ARG" "$LOGG" </dev/null >/dev/null 2>&1 &
+' _ "$FAS_A_ARG" "$FAS_B_ARG" "$FAS_C_ARG" "$LOGG" </dev/null >/dev/null 2>&1 &
```

Inuti nohup-blocket (parametrarna $1..$4) laggs fas C till efter fas B. Kors pa samma server som fas B (KUNDFLODE=1); fas B stoppar inte servern forrns efter fas C.

```diff
-    FAS_A="$1"; FAS_B="$2"; LOGG="$3"
+    FAS_A="$1"; FAS_B="$2"; FAS_C="$3"; LOGG="$4"
@@
         PB=$((PB1 + PB2)); FB=$((FB1 + FB2)); EB=$((EB1 + EB2)); SB=$((SB1 + SB2))
         echo "FAS B RESULTAT: passed=$PB failed=$FB errors=$EB skipped=$SB" >> "$LOGG"
     fi
-    bash scripts/server.sh stop >> "$LOGG" 2>&1
+
+    # Fas C: Playwright-canvas, seriellt pa KUNDFLODE=1-servern.
+    PC=0; FC=0; EC=0; SC=0
+    if [ -n "$FAS_C" ]; then
+        LASTC=$(kor_fas C "$FAS_C" nej)
+        set -- $LASTC
+        PC="$1"; FC="$2"; EC="$3"; SC="$4"
+    fi
+    bash scripts/server.sh stop >> "$LOGG" 2>&1
     fi
@@
-    PT=$((PA + PB)); FT=$((FA + FB)); ET=$((EA + EB)); ST=$((SA + SB))
+    PT=$((PA + PB + PC)); FT=$((FA + FB + FC)); ET=$((EA + EB + EC)); ST=$((SA + SB + SC))
     echo "SVIT RESULTAT: passed=$PT failed=$FT errors=$ET skipped=$ST" >> "$LOGG"
     if [ "$ST" -gt 10 ] || [ "$FT" -gt 0 ] || [ "$ET" -gt 0 ]; then
         echo "SVIT STOPP: skipped=$ST failed=$FT errors=$ET" >> "$LOGG"
     fi
```

Note: ovan har en tankt dubblet-`fi`; i den faktiska patchen placeras fas C innan den existerande `bash scripts/server.sh stop`-raden (steg 192 i filen).

### STOPP-reglerna (summering)

- Varje fas loggar egen rad `FAS X RESULTAT: passed=P failed=F errors=E skipped=S` (precis som idag for A, B1, B2).
- `SVIT RESULTAT` summerar alla faser: `PT = PA + PB + PC`, `FT = FA + FB + FC`, `ET = EA + EB + EC`, `ST = SA + SB + SC`.
- STOPP-villkoren ar oforandrade: `ST > 10` eller `FT > 0` eller `ET > 0`. Fas C skipped (vanligen 0) adderas till ST. Fas C fail eller error triggar STOPP exakt som i fas A/B.
- Nollskyddet (`PC=0; FC=0; EC=0; SC=0` innan if-blocket) halls i linje med fas A/B.

### Uppskattad tidskostnad

Ur output/kartlaggning_557/resultat.md, seriell korning per fil (median av 5 varv):

| Fil | Varv-tid |
|-----|----------|
| tests/test_steg3_355.py | 153 s |
| tests/test_etiketter_overlapp_362.py | 51 s |
| tests/test_fasad_forhandsvisning_463.py | 53 s |
| tests/test_skorsten_nock_475.py | 54 s |

Summa fas C seriellt: ca 311 s (ca 5 min 11 s) + overhead for pytest-start (~5 s per fil = 20 s). **Ca 5-6 min extra per svitkorning.**

Idag kor dessa 4 filer i fas A med xdist (-n 4 --dist=loadfile), dar varje fil hamnar pa en worker. Grov isolerad tid blir maxima(153, 51, 53, 54) = 153 s, men filerna delar workers med andra testfall sa real-vinsten ar lagre. Netto: fas C lagger ca 3-4 min pa total svit-tid (fas A blir snabbare nar 4 canvas-filer tas bort).

### Alternativ (icke-rekommenderade)

1. `xdist_group='playwright_canvas'` pa fil-niva: behover pytest-dist-plugin-konfig i conftest.py; tester andras. Fallet enligt 557 ligger inte i xdist sjalv utan i parallellt globalt tillstand mot servern.
2. Hojda Playwright-timeouter: dol riktig regression; oversiggs i 557.
3. `pytest-randomly` med fast seed: pluginen ar inte installerad; infor ny dependency.

Fas C-forslaget andrar bara svit.sh, inga tester, inga kodfiler i startklart/.

### Nasta steg

Forslaget kraver godkannande av Max innan scripts/svit.sh andras. Deploy 562d kor sviten i morgon enligt dagens script; patchen kan tillampas tidigast efter 562d, i en separat natt-/verktygssession.
