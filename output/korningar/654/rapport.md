# 654 - Natt: utredning varfor kon skriver AVBRUTEN efter fullbordade sessioner

Spec: /Users/max/StartKlart/output/spec/654_natt_utredning_avbruten.md (1512 bytes, bekraftat).

## BCC - fakta

### Git-lage (ingen andring)

```
$ git branch --show-current
main
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

Status: OK.

### Bevakaren: hur KLAR/AVBRUTEN beslutas

`scripts/ko/bevakare.py`:

- `_skriv_klar(mapp, exit_kod, forsok, head_fore, head_efter)` rad 493-506: skriver `KLAR` i jobbmappen. Bytter en existerande `AVBRUTEN` till `AVBRUTEN_FEL` fore KLAR skrivs. Kallas fran `_efterarbete` rad 705 efter att `granska.py`/`granska_kort.py` kort.
- `_skriv_avbruten(mapp, orsak)` rad 455-459: skriver `AVBRUTEN` med orsak. Kallas fran:
  - `_efterarbete` rad 685: orsak `nadde max forsok utan rapport.md` - om `rapport.md` saknas OCH `_har_assistent_turn` ar True.
  - `_ta_jobb` rad 726: orsak `utloggad`.
  - `_kontroller_vid_anrop` rad 777: orsak storleksoverskridande.
  - `_kontroller_vid_anrop` rad 786: orsak `PAGAR saknar PID och ingen claude-process aktiv`.
  - `_kontroller_vid_anrop` rad 793: orsak `processen finns inte (omstart?)` nar `_lever(pid)` returnerar False.

`_lever(pid)` rad 289-296: `os.kill(pid, 0)` - True om processen svarar. `_kontroller_vid_anrop` laser PID ur PAGAR via `_las_pid` rad 772.

PAGAR skrivs tva ganger per jobb: forst av `_ta_jobb` rad 720 med `os.getpid()` (bevakarens PID), sedan av `_kor_claude` rad 625 med `proc.pid` (claudes PID, eftersom `_skriv_pagar` ar `w`-mode). Den sista skrivningen galler.

Status: OK.

### Tabell (UTC-tider ur bevakare.log, filtider ur stat i CET=UTC+1)

```
Session  PAGAR(UTC)   BEV.omst(UTC)  AVBRUTEN(UTC)  rapport(CET)   claude.jsonl(CET)  exit forsok langd    villkor
633b     10:10:30     10:26:28       11:31:46       25/11 12:30:30 25/11 12:30:52     -    -      ~2h20    processen finns inte (omstart?)
633e     12:54:47     13:09:49       13:38:55       25/11 14:37:45 25/11 14:38:29     -    -      ~1h44    processen finns inte (omstart?)
635b     14:29:25     14:45:00       14:48:00       25/11 15:47:32 25/11 15:48:00     -    -      ~1h19    processen finns inte (omstart?)
635c     15:16:05     15:31:05       15:52:11       25/11 16:51:39 25/11 16:51:59     -    -      ~1h36    processen finns inte (omstart?)
639d     08:12:17     08:28:04       08:59:12       26/11 09:58:24 26/11 09:58:55     -    -      ~1h47    processen finns inte (omstart?)
642b     10:45:28     11:01:22       11:24:29       26/11 12:23:31 26/11 12:23:33     -    -      ~1h38    processen finns inte (omstart?)
644b     13:04:30     13:19:43       13:52:51       26/11 14:52:13 26/11 14:52:50     -    -      ~1h48    processen finns inte (omstart?)
640      00:00:10     -              -              -              -                  0    1      ~45m     KLAR exit=0 forsok=1
652      21:12:30     -              -              -              -                  0    1      ~1m      KLAR exit=0 forsok=1
```

Rad ur `scripts/ko/vakt.py`:
```
2026-11-25T10:26:28Z BEVAKARE omstartad
2026-11-25T13:09:49Z BEVAKARE omstartad
2026-11-25T14:45:00Z BEVAKARE omstartad
2026-11-25T15:31:05Z BEVAKARE omstartad
2026-11-26T08:28:04Z BEVAKARE omstartad
2026-11-26T11:01:22Z BEVAKARE omstartad
2026-11-26T13:19:43Z BEVAKARE omstartad
```

Alla sju b-sessioner har `BEVAKARE omstartad` exakt 15-16 min efter PAGAR. 640 och 652 har inget `BEVAKARE omstartad`.

Nyckelord: villkor.

Status: OK.

## BCD - orsak och forslag

### Gemensam orsak

`scripts/ko/vakt.py:_lista_pagar()` rad 142 matchar bara `re.fullmatch(r'\d+', n)` - alltsa ren siffra, utan bokstavssuffix. Sessioner `633b`, `633e`, `635b`, `635c`, `639d`, `642b`, `644b` ar osynliga for vakten. Nar `_bevakare_tyst()` rad 201-218 upptacker att `bevakare.log` ar tyst > 15 min (`BEV_TYST_SEK=900`), loopar den `_lista_pagar()` for att se om nagon claude kor. b-sessionen finns inte i listan, sa vakten tror ingen claude kor och kickstartar `ai.startklart.ko` med `launchctl kickstart -k`.

Kickstart `-k` skickar SIGTERM/SIGKILL till den kvarvarande bevakar-processen (den som sitter i `proc.wait()` i `_kor_claude` rad 632). Claude overlever eftersom `subprocess.Popen(..., start_new_session=True)` ger claude en egen session; claudes stdout-fd till `claude.jsonl` ar en egen kopia och forblir oppen. Claude skriver klart `rapport.md` och sista jsonl-rader som en orphan-process.

Nar claude sedan slutar normalt dor dess PID. Nasta bevakare-tick (via launchd 60 s) kor `_kontroller_vid_anrop` rad 756-796 som laser PAGAR med claudes nu-doda PID -> `_lever(pid)=False` -> skriver AVBRUTEN rad 793 med orsak `processen finns inte (omstart?)`. Den gamla bevakaren hann aldrig kora `_efterarbete` som skulle ha skrivit KLAR.

Bevis: alla sju AVBRUTEN-filer har `orsak: processen finns inte (omstart?)`. Alla har exakt 15-16 min mellan PAGAR och `BEVAKARE omstartad` i `vakt.log`. Alla har `rapport.md` och sista `claude.jsonl`-rad skrivna < 1 minut fore AVBRUTEN-tid (CET-filtid omraknad till UTC). Ingen session har `claude_1.jsonl`, sa `--resume`-vag utesluten. 640/652 (ren siffra) drabbas inte eftersom vakten ser dem och `_bevakare_tyst` returnerar innan kickstart.

Status: OK.

### Forslag (patch output/utredning_654/bevakare.patch)

Andra regex i `scripts/ko/vakt.py:_lista_pagar()` rad 142 fran `r'\d+'` till `r'\d+[b-z]?'`. Da ser vakten aven b/c/d/e-sessioner, `_bevakare_tyst` returnerar innan kickstart sa lange en claude-process lever for en b-session, och bevakaren halls levande tills claude slutar. Som bonus fungerar `_hangd` och `_omstart` ocksa for b-sessioner.

Verifiering:
```
$ git apply --check output/utredning_654/bevakare.patch
OK
```

Risk: ingen funktionsforlust. `_bevakare_tyst` kickstartar fortfarande om claude inte kor och bevakaren tystnat.

Rapport: `output/utredning_654/rapport.md` (orsak, patch, risk, test).

Status: OK.

### Oforandrad git-status

```
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

Status: OK.

Nyckelord: SAMLAT.

## Forslag

- Applicera `output/utredning_654/bevakare.patch` (en-rads regex-fix i `scripts/ko/vakt.py`) i en kommande session som har deploy-godkannande for scripts/.
- Overvag ocksa att `_bevakare_tyst` kompletteras med `pgrep -f 'claude -p'` som fallback - sa ar den robust mot framtida namnmonster bortom `\d+[b-z]?`.
- Overvag att lagga ett test `tests/test_vakt_sessionsnamn.py` som verifierar att `_lista_pagar` listar en `654x`-mapp.

## HEAD / branch / status

```
$ git rev-parse HEAD
aefb0acf820cfeed578d92babd81b017196c02bb
$ git rev-parse origin/main
aefb0acf820cfeed578d92babd81b017196c02bb
$ git branch --show-current
main
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

VPS: ej kontrollerad.

SAMLAT
