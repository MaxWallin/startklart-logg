# 654 - Utredning: AVBRUTEN efter fullbordade b-sessioner

## Orsak

`scripts/ko/vakt.py:_lista_pagar()` (rad 142) matchar bara mappar med namnet `\d+`, inte `\d+[b-z]?`. Alla sessioner med bokstav-suffix (633b, 633e, 635b, 635c, 639d, 642b, 644b) ar osynliga for vakten.

Nar bevakaren vantar i `proc.wait()` pa claude (rad 632) uppdaterar den inte `bevakare.log`. Efter `BEV_TYST_SEK=15 min` (rad 27) kor vakten `_bevakare_tyst()` (rad 201-218). Den loopar `_lista_pagar()` for att se om claude kor i nagon session - men b-sessionen finns inte med i listan, sa vakten tror ingen claude kor och kickstartar bevakaren med `launchctl kickstart -k ai.startklart.ko`.

Kickstart med `-k` skickar SIGTERM/SIGKILL till den kvarvarande bevakar-processen. Claude overlever eftersom `_kor_claude` kor `subprocess.Popen(..., start_new_session=True)` (bevakare.py rad 624). Claude kor vidare som orphan och skriver klart `rapport.md` och sista jsonl-rader.

Nar claude slutar (normalt exit) dor dess PID. Nasta launchd-tick startar en ny bevakare. `_kontroller_vid_anrop()` (bevakare.py rad 756-796) laser PAGAR som har claudes nu-doda PID, `_lever(pid)` returnerar False, och AVBRUTEN skrivs med orsak `processen finns inte (omstart?)` (rad 791-796).

Den gamla bevakaren hann aldrig kora `_efterarbete()` som skulle ha kort `granska.py`, skrivit KLAR och tagit bort PAGAR-markoren. Ingen `claude_1.jsonl` finns, sa det var inte `--resume`-vag.

## Bevis

Loggar (UTC) och filtider (CET=UTC+1):

| Session | PAGAR (UTC) | BEVAKARE omstartad (UTC) | AVBRUTEN (UTC) | rapport.md mtime (CET) | claude.jsonl mtime (CET) |
|---------|-------------|--------------------------|----------------|------------------------|--------------------------|
| 633b    | 10:10:30    | 10:26:28 (+16 min)       | 11:31:46       | 12:30:30               | 12:30:52                 |
| 633e    | 12:54:47    | 13:09:49 (+15 min)       | 13:38:55       | 14:37:45               | 14:38:29                 |
| 635b    | 14:29:25    | 14:45:00 (+15 min)       | 14:48:00       | 15:47:32               | 15:48:00                 |
| 635c    | 15:16:05    | 15:31:05 (+15 min)       | 15:52:11       | 16:51:39               | 16:51:59                 |
| 639d    | 08:12:17    | 08:28:04 (+15 min)       | 08:59:12       | 09:58:24               | 09:58:55                 |
| 642b    | 10:45:28    | 11:01:22 (+16 min)       | 11:24:29       | 12:23:31               | 12:23:33                 |
| 644b    | 13:04:30    | 13:19:43 (+15 min)       | 13:52:51       | 14:52:13               | 14:52:50                 |

Alla sju foljer samma monster: PAGAR -> 15-16 min -> BEVAKARE omstartad (vakten) -> claude fortsatter i orphan-session tills den sjalv slutar -> AVBRUTEN skrivs av nasta bevakare-tick.

Jamforelse med KLAR-sessioner (640 och 652): bada kordes under 15 min (640: 00:00:10 -> 00:45:37 = 45 min dock utan kickstart; 652: 21:12:30 -> 21:13:45 = 1 min). 652 var sa kort att `_bevakare_tyst` inte hann slaa till. 640 skrev KLAR trots lang korning - sannolikt for att PAGAR-mappen 640 (ren siffra) ses av vakten och claude-processen hittades i `_lista_pagar`, sa `_bevakare_tyst` returnerade innan kickstart.

## Patch (output/utredning_654/bevakare.patch)

Andra regex i `scripts/ko/vakt.py:_lista_pagar()` fran `r'\d+'` till `r'\d+[b-z]?'`. Da ser vakten aven b/c/d/e-sessioner och kickstartar inte bevakaren medan en sadan claude kor.

Verifierad med `git apply --check`: OK.

## Risk

Ingen funktionsforlust. `_hangd` (rad 155-171) och `_omstart` (rad 174-198) anvander ocksa `_lista_pagar()` och fungerar sedan aven for b-sessioner - vilket ar onskvart (hangda b-sessioner stoppas, omstart fungerar). `_bevakare_tyst` kickstartar fortfarande om bevakaren faktiskt hanger utan att en claude kor.

## Test

1. Starta en b-session (t.ex. 654b) som tar > 15 min.
2. Kontrollera `output/ko/vakt.log` - ska INTE innehalla `BEVAKARE omstartad` i det fonstret.
3. Vid slut: `output/ko/654b/KLAR` skrivs, inte `AVBRUTEN`.
4. Regression: `output/ko/vakt.log` ska fortfarande kunna logga `BEVAKARE omstartad` om claude faktiskt dor och bevakaren hanger utan jobb.

Alternativ (ej patchad): bevakaren kan skriva en heartbeat till `bevakare.log` varje minut medan den vantar pa claude - men det blaser upp loggen och kraver ett separat trad eller SIGALRM. Enklare att utvidga regexen.
