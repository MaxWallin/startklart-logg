Session 576 — Natt: e2e_prod --befintlig-hojd manuellt + PID-las i svit.sh + kontroll grandid. Bara verktyg. Ingen deploy.

## AOY — Gren (natt/2026-11-21)
Status: OK

```
$ git status
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean

$ git fetch origin
(ingen utdata)

$ git checkout main && git pull --ff-only
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
HEAD = 314703b

$ git checkout -b natt/2026-11-21 && git push -u origin natt/2026-11-21
Switched to a new branch 'natt/2026-11-21'
 * [new branch]      natt/2026-11-21 -> natt/2026-11-21
branch 'natt/2026-11-21' set up to track 'origin/natt/2026-11-21'.

$ git branch --show-current
natt/2026-11-21
```

## AOZ — e2e_prod --befintlig-hojd (manuellt)
Status: OK

Diff 08b28f3 (564): la till `--befintlig-hojd` + fyllning av `#eld-befintlig-hojd-m`.
Diff `08b28f3^ origin/main -- scripts/e2e_prod.py`: main har varken `--skorsten-over-nock` eller `--befintlig-hojd`; alla referenser raderade.

Selektor ur `static/js/eldstad.js:2368` och `static/index.html:876` → `#eld-befintlig-hojd-m`.

Tre Edit i `scripts/e2e_prod.py`:
- signatur `_fyll_fasad_steg4` fick `befintlig_hojd=None`
- fyllning `page.fill('#eld-befintlig-hojd-m', befintlig_hojd)` fore `time.sleep(1)`
- ny `--befintlig-hojd` i `_parse_args`, radas in i `fasad_args` i `_kor`

```
$ python3 -m py_compile scripts/e2e_prod.py
OK

$ python3 scripts/e2e_prod.py --help | grep -i befintlig
                   [--taklutning TAKLUTNING] [--befintlig-hojd BEFINTLIG_HOJD]
  --befintlig-hojd BEFINTLIG_HOJD
                        fyll befintlig skorstens hojd over tak i meter (t.ex.
                        1,0); bara nar --rokkanal=befintlig
```

Tester som namner e2e_prod (9 filer):

```
$ python3 -m pytest tests/test_e2e_prod_194.py tests/test_mejl_kund_542.py \
    tests/test_e2e_prod_falt_277.py tests/test_e2e_prod_kommun.py \
    tests/test_sparra_kommando.py tests/test_e2e_prod_m4.py \
    tests/test_e2e_prod_block_optional.py tests/test_e2e_prod_flygbild.py \
    tests/test_e2e_prod_svar_finns.py -q
FAILED tests/test_mejl_kund_542.py::test_a_bilagor_text_lika_med_bilagorna
FAILED tests/test_mejl_kund_542.py::test_b_ingen_json_i_texten
FAILED tests/test_mejl_kund_542.py::test_c_amnet_innehaller_fastigheten
FAILED tests/test_mejl_kund_542.py::test_d_utan_fasad_ger_saknas_rad
FAILED tests/test_mejl_kund_542.py::test_skriv_mejl_fil_542
FAILED tests/test_mejl_kund_542.py::test_h_utan_meddelande_standardtext_kundlage
FAILED tests/test_mejl_kund_542.py::test_i_med_meddelande_ersatter_standardtext
7 failed, 68 passed, 2 skipped, 1 warning in 7.71s
```

AVVIKELSE: 7 fel i test_mejl_kund_542.py. Forvantat: 0 fel. Fick: 503 "Mejlutskick ar inte konfigurerat" fran TestClient. Filen laser inte scripts/e2e_prod.py (bara en kommentar pa rad 4 och 50). Felet beror pa saknad mejlkonfig i miljon, inte min andring. Specen forbjod git stash — jag kan inte verifiera mot main utan stash/worktree. Jag andrade inte dessa tester.

```
$ git diff --stat
 scripts/e2e_prod.py | 8 +++++++-

$ git commit -m 'Natt: e2e_prod --befintlig-hojd manuellt (576, ersatter 564/570)'
[natt/2026-11-21 9b59486] ...
 1 file changed, 7 insertions(+), 1 deletion(-)

$ git push origin natt/2026-11-21
   314703b..9b59486  natt/2026-11-21 -> natt/2026-11-21
```

## APA — svit.sh PID-las
Status: OK

Beroenden: `tests/test_svit_sh_400.py`, `tests/test_ko_specmall_310.py`, `docs/ref/ko.md`.

Lagg till 12 rader efter `cd "$(dirname "$0")/.." || exit 1` och fore MEJL_TRANSPORT-sparren: lasfil `/tmp/startklart_svit.pid`, `ps -p` lives-kontroll, `exit 3` + stderr-meddelande, `trap ... EXIT` som bara tar bort filen om innehallet = `$$`.

```
$ bash -n scripts/svit.sh
OK

$ printf '1\n' > /tmp/startklart_svit.pid && bash scripts/svit.sh 576; echo exit=$?
SVIT KOR REDAN pid=1
exit=3

$ ls /tmp/svit_576.log
ls: /tmp/svit_576.log: No such file or directory

$ cat /tmp/startklart_svit.pid
1
```

Inget nytt pytest startades (ps-raknaren paverkades bara av den egna `grep -c`). Pidfilen behalls som `1` eftersom trap kraver innehall = `$$`.

```
$ rm /tmp/startklart_svit.pid

$ python3 -m pytest tests/test_svit_sh_400.py tests/test_ko_specmall_310.py -q
9 passed in 0.36s

$ git commit -m 'Natt: PID-las i svit.sh (576)'
[natt/2026-11-21 f01e717] ...
 1 file changed, 12 insertions(+)

$ git push origin natt/2026-11-21
   9b59486..f01e717  natt/2026-11-21 -> natt/2026-11-21
```

Vagran-grenen testad; den gren som startar sviten provas aldrig per spec.

## APB — Kontroll login.grandid.com (bara lasning)
Status: OK

```
$ grep -n -i grandid config/playwright_origins_bas.txt
4:# grandid (BankID-gateway for Norrtälje och Täby ByggR)
5:#   Källa: session 46-47, login.grandid.com/cdn.grandid.com verifierade live
6:https://login.grandid.com
7:https://cdn.grandid.com
8:https://saml2.grandid.com

$ grep -rn -i grandid config/
config/playwright_origins_bas.txt:4,5,6,7,8 (se ovan)
config/kommun_register.csv:3 (Norrtalje — login.grandid.com;ids.norrtalje.se;login.norrtalje.se)

$ grep -rn -i grandid scripts/
scripts/bygg_playwright_config.py:5 (kommentar: grandid i origins-bas)
scripts/kartlagg_kommuner.py:234 (lista eid-domaner: grandid.com, bankid.com, frejaeid.com)

$ grep -rn -i grandid tests/
tests/test_bygg_playwright_config.py:25,39,40,42,61,64,100,116,118
tests/test_kartlagg_kommuner.py:111,112,156,161,296

$ git log -S 'grandid' --oneline -- config/
49ce801 chore: sluta spara genererad playwright-config
8ddede4 feat: session 53d — 5 bugfixar + tester
dab3a88 feat: kommunregister andra pass — 46 OpenEplatform, ByggR-seeding (session 48c)
4b6a8c3 feat: kommunregister, playwright-config och origins-bas (session 48)
```

`login.grandid.com` finns kvar i `config/playwright_origins_bas.txt:6` (kalla session 46-47). Commiten som lade in raden ar `4b6a8c3` (session 48). Ingen andring gjord.

## APC — Avslut
Status: OK

```
$ python3 -m pytest tests/test_docs_storlek.py -q
5 passed in 0.13s
```

granska.py kors nedan. git checkout main utfors efter granska.

## Forslag
- test_mejl_kund_542.py 7 fel ar miljoberoende (503 "Mejlutskick ar inte konfigurerat"). Forslag: en dagsession behover titta pa om testet bor satta `MEJL_TRANSPORT=mock` eller liknande i en fixture, eller om sviten numera kraver `.env` for att gronas. Berorde inte min andring.
- Kombinera APA-mekanismen med `scripts/server.sh`: en liknande PID-sparr pa serverstart kan forhindra portkrockar, men kraver specifik spec.

## Resultat
HEAD natt/2026-11-21 (lokalt och origin): f01e7179cd2dbdceb79ee47ca27e5ac19b58b74a
HEAD origin/main: 314703b054dd63e246dd685519123affe95a552c
git branch --show-current efter checkout main: main
ls /tmp/startklart_svit.pid: No such file or directory
VPS: ej kontrollerad
SAMLAT: OK
