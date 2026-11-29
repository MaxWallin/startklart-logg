# 655 - Natt: vakten ser sessioner med bokstavssuffix

## BCE - fix
Nyckelord: suffix

Spec 1729 bytes:
```
    1729 output/spec/655_natt_vakt_suffix.md
```

git status (ren), fetch, checkout natt/2026-11-27, pull --ff-only:
```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
Switched to branch 'natt/2026-11-27'
Your branch is up to date with 'origin/natt/2026-11-27'.
Already up to date.
```

git log -1 (grenens topp fore fix):
```
0162bb8 Skordare 653: komplettering ur sidan och sok_kommun
```

git apply bevakare.patch utan fel. git diff efter patch (exakt den raden i _lista_pagar):
```
diff --git a/scripts/ko/vakt.py b/scripts/ko/vakt.py
-        if not os.path.isdir(mapp) or not re.fullmatch(r'\d+', n):
+        if not os.path.isdir(mapp) or not re.fullmatch(r'\d+[b-z]?', n):
```

Ny testfil tests/test_vakt_sessionsnamn_655.py (unittest via pytest, tmp-katalog, ingen launchctl, inga riktiga processer) som listar 654 och 654b med PAGAR och inte mapp utan PAGAR, inte 'arkiv', inte '654bb'.

Status: OK

## BCF - test och avslut
Nyckelord: SAMLAT

Ny test + alla befintliga som importerar vakt/bevakare (grep -l 'vakt\|bevakare' tests/):
```
tests/test_vakt_sessionsnamn_655.py .                                    [  1%]
tests/test_ko_bevakare.py .................                              [ 21%]
tests/test_ko_deploy_godkand.py ..............                           [ 39%]
tests/test_ko_vakt.py .......                                            [ 47%]
tests/test_bevakare_kvot_245.py ....                                     [ 52%]
tests/test_ko_las_dod.py ...                                             [ 56%]
tests/test_bevakare_avbruten.py ........                                 [ 65%]
tests/test_bevakare_449.py ....                                          [ 70%]
tests/test_ko_utloggning.py ......                                       [ 78%]
tests/test_granska_kort_191.py ....                                      [ 82%]
tests/test_mejl_vakt_555.py ....                                         [ 87%]
tests/test_neon_vakt_191.py ....                                         [ 92%]
tests/test_ko_utloggning_toolresult.py ......                            [100%]
======================== 82 passed, 1 warning in 43.40s ========================
```

Pytest-slutrad: 82 passed, 1 warning in 43.40s. Playwright: EJ KORD (specen krav inte).

Commit och push:
```
[natt/2026-11-27 3b1769e] Ko 655: vakten ser sessioner med bokstavssuffix
 2 files changed, 50 insertions(+), 1 deletion(-)
 create mode 100644 tests/test_vakt_sessionsnamn_655.py
To https://github.com/MaxWallin/StartKlart.git
   0162bb8..3b1769e  natt/2026-11-27 -> natt/2026-11-27
```

Status: OK

## HEAD

- HEAD natt/2026-11-27: 3b1769e758290369208ea18478e2345750a1f787
- origin/natt/2026-11-27: 3b1769e758290369208ea18478e2345750a1f787
- origin/main: aefb0acf820cfeed578d92babd81b017196c02bb
- git branch --show-current: main
- VPS ej kontrollerad

SAMLAT

## Forslag

Inga.
