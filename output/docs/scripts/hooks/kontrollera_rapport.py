#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Stop-hook: kontrollerar att avslutsrapporten ar komplett.

Kors automatiskt nar Claude Code avslutar en session.
Claude Code skickar JSON pa stdin med transcript_path och stop_hook_active.
Avslutar med exit 2 (blockera) om rapport saknas eller ar ofullstandig.

Tillfalling avstangning: satt miljovariabler STOP_HOOK_ACTIVE=true.
"""
import os
import re
import sys
import json

_RE_BETECKNING = re.compile(r'[A-Z]+\d+[a-z]?')
_RE_INTERVALL = re.compile(r'([A-Z]+)(\d+)[\u2013\-]([A-Z]+)(\d+)')
_RE_UNICODE_ESC = re.compile(r'\\u([0-9a-fA-F]{4})')

_EJ_KORD = 'EJ K\u00d6RD'
_STOPP = 'STOPP'


def _extrahera_text(content):
    text = ''
    for block in content or []:
        if isinstance(block, dict) and block.get('type') == 'text':
            text += block.get('text', '')
        elif isinstance(block, str):
            text += block
    return text


def _las_jsonl(raw_text):
    """Parsrar JSONL-format till lista av (role, text, is_summary).

    Hoppar over stop-hook-aterkoppling (isMeta) och tool_result-turer.
    is_summary=True: sammanfattningstur (isCompactSummary) — anvands som reserv.

    Poster med samma message.id slas ihop i ordning (streaming-poster for samma
    svar kan sparas som separata JSONL-rader med samma id).
    """
    turns = []
    mid_to_idx = {}
    for line in raw_text.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except Exception:
            continue
        if obj.get('isMeta'):
            continue
        msg = obj.get('message', {})
        role = msg.get('role', '')
        if role not in ('user', 'assistant'):
            continue
        content = msg.get('content', [])
        if any(isinstance(b, dict) and b.get('type') == 'tool_result' for b in content):
            continue
        text = _extrahera_text(content)
        is_summary = bool(obj.get('isCompactSummary'))
        mid = msg.get('id', '')
        if mid and mid in mid_to_idx:
            if text:
                i = mid_to_idx[mid]
                r, t, s = turns[i]
                turns[i] = (r, t + text, s)
        else:
            if text:
                if mid:
                    mid_to_idx[mid] = len(turns)
                turns.append((role, text, is_summary))
    return turns


def _normalisera_unicode(text):
    """Konverterar literal \\uXXXX till riktiga tecken (uppstar i JSONL char-arrays)."""
    return _RE_UNICODE_ESC.sub(lambda m: chr(int(m.group(1), 16)), text)


def _sista_avslutsrapport(turns):
    """Returnera (idx, text) for sista assistant-tur som innehaller 'avslutsrapport'.

    Om ingen sadan tur finns returneras (None, '').
    """
    for i in range(len(turns) - 1, -1, -1):
        role, text, _is_summary = turns[i]
        if role == 'assistant' and 'avslutsrapport' in text.lower():
            return i, text
    return None, ''


def _hitta_rapportrad(turns, fore_idx=None):
    """Hitta senaste anvandarpromptens rapportrad (soker baklanges fore fore_idx).

    Prioriterar riktiga turer over sammanfattningsturer (isCompactSummary).
    Sammanfattningsturer anvands som reserv om ingen riktig prompt hittas.

    Stoder tva format:
    - Nytt: 'Rapportrad: A1, A2, B1' (egen rad i prompten)
    - Gammalt: 'Avslutsrapport: A1-A3, B1, HEAD' (kolon kravs — utesluter sammandrag)
    """
    summary_fallback = None
    for i in range(len(turns) - 1, -1, -1):
        if fore_idx is not None and i >= fore_idx:
            continue
        role, text, is_summary = turns[i]
        if role != 'user':
            continue
        lines = text.splitlines()
        rad = None
        for r in lines:
            if r.strip().lower().startswith('rapportrad:'):
                rad = _normalisera_unicode(r.strip())
                break
        if rad is None:
            for r in lines:
                if r.strip().lower().startswith('avslutsrapport:'):
                    rad = _normalisera_unicode(r.strip())
                    break
        if rad is None:
            continue
        if not is_summary:
            return rad
        if summary_fallback is None:
            summary_fallback = rad
    return summary_fallback


def _expandera_beteckningar(rad):
    """Expandera intervall och extrahera enskilda beteckningar."""
    beteckningar = set()
    for m in _RE_INTERVALL.finditer(rad):
        b1, start, b2, slut = m.group(1), int(m.group(2)), m.group(3), int(m.group(4))
        if b1 == b2:
            for i in range(start, slut + 1):
                beteckningar.add('%s%d' % (b1, i))
    rad_utan_intervall = _RE_INTERVALL.sub(' ', rad)
    for m in _RE_BETECKNING.finditer(rad_utan_intervall):
        beteckningar.add(m.group(0))
    return beteckningar


def _ta_bort_rapportrad(rapport):
    """Ersatter assistentens Rapportrad:-rad med blanksteg.

    Bevarar radlaengd och textpositioner sa att _kontrollera_kodblock
    fungerar korrekt trots att raden maskeras.
    """
    result = []
    for rad in rapport.splitlines(True):
        stripped = rad.rstrip('\n\r')
        if stripped.strip().lower().startswith('rapportrad:'):
            result.append(' ' * len(stripped) + rad[len(stripped):])
        else:
            result.append(rad)
    return ''.join(result)


def _kontrollera_kodblock(rapport, beteckningar):
    """Kontrollerar att varje sektion har ett kodblock om inte EJ KORD/STOPP.

    En sektion stracker sig fran beteckningen till nasta beteckning i texten.
    Sektioner med 'EJ KORD' eller 'STOPP' undantas fran kodblocks-kravet.
    HEAD undantas alltid.
    Returnerar lista med beteckningar som saknar kodblock.
    """
    kandidater = beteckningar - {'HEAD'}
    if not kandidater:
        return []

    # Hitta position for varje beteckning i rapporten
    positions = []
    for bet in kandidater:
        pattern = r'\b' + re.escape(bet) + r'\b'
        m = re.search(pattern, rapport, re.IGNORECASE)
        if m:
            positions.append((m.start(), bet))

    positions.sort()

    saknar = []
    for i, (start, bet) in enumerate(positions):
        end = positions[i + 1][0] if i + 1 < len(positions) else len(rapport)
        sektion = rapport[start:end]
        sektion_upper = sektion.upper()
        if _EJ_KORD in sektion_upper or _STOPP in sektion_upper:
            continue
        if '```' not in sektion:
            saknar.append(bet)

    return sorted(saknar)


def _har_marker(turns, marker):
    """Returnerar True om nagon anvandarprompt innehaller 'marker: ja' (skiftlagesokansligt)."""
    needle = (marker + ': ja').lower()
    for _role, text, _is_summary in turns:
        if _role == 'user' and needle in text.lower():
            return True
    return False


def _kodblock_innehall(text):
    """Returnerar lista av (start_pos, innehall) for varje kodblock (```...```)."""
    resultat = []
    i = 0
    while True:
        start = text.find('```', i)
        if start == -1:
            break
        end = text.find('```', start + 3)
        if end == -1:
            break
        block = text[start + 3:end]
        # Hoppa over sprakindikator pa forsta raden
        lines = block.splitlines()
        if lines and not lines[0].strip():
            lines = lines[1:]
        elif lines and lines[0].strip().isalpha():
            lines = lines[1:]
        resultat.append((start, lines))
        i = end + 3
    return resultat


_RE_LOG_HEADER = re.compile(r'^# \d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z \$ ')


def _parse_log_posts(log_text):
    """Delar upp k.log i en lista av sets, en per kommandopost.

    Varje post innehaller kommandoraden (avescapad) och utdataraderna.
    Om loggen saknar rubriker returneras en lista med en post (all text).
    """
    posts = []
    current = set()
    in_post = False
    has_headers = any(_RE_LOG_HEADER.match(l) for l in log_text.splitlines())
    if not has_headers:
        return [set(log_text.splitlines())]
    for line in log_text.splitlines():
        if _RE_LOG_HEADER.match(line):
            if in_post and current:
                posts.append(current)
            current = set()
            in_post = True
            cmd = _RE_LOG_HEADER.sub('', line).rstrip()
            cmd_unescaped = cmd.replace('\\ ', ' ').rstrip()
            if cmd_unescaped:
                current.add(cmd_unescaped)
        elif line.startswith('# exit:'):
            pass
        elif in_post:
            current.add(line)
    if in_post and current:
        posts.append(current)
    return posts if posts else [set()]


def _kontrollera_loggkrav(rapport, log_path):
    """Kontrollerar att >=80% av raderna i varje kodblock finns i en enda loggpost.

    Returnerar felmeddelande eller None.
    """
    try:
        with open(log_path, 'r', encoding='utf-8', errors='replace') as f:
            log_text = f.read()
    except Exception:
        return 'Loggkrav: kan inte lasa %s.' % log_path

    posts = _parse_log_posts(log_text)
    block_fel = []

    for i, (_pos, lines) in enumerate(_kodblock_innehall(rapport), start=1):
        icke_tomma = [r for r in lines if r.strip()]
        if not icke_tomma:
            continue
        basta_andel = max(
            sum(1 for r in icke_tomma if r in post) / len(icke_tomma)
            for post in posts
        ) if posts else 0.0
        if basta_andel < 0.80:
            block_fel.append('kodblock %d (%.0f%% i loggen, krav 80%%)' % (i, basta_andel * 100))

    if block_fel:
        return ('Loggkrav: kodblock saknas i %s: %s. '
                'Kor kommandon via scripts/k.sh sa att utdata loggas.' %
                (log_path, '; '.join(block_fel)))
    return None


def _hitta_prompt_nyckelord(turns, beteckningar, fore_idx=None):
    """Hitta nyckelord per beteckning ur anvandarpromptens rader.

    Format: 'G1: pytest, test, hook' (kolon kravs efter beteckning).
    Returnerar dict {beteckning: [nyckelord]}.
    Soker baklanges; anvander forsta treff per beteckning.
    """
    nyckelord = {}
    for i in range(len(turns) - 1, -1, -1):
        if fore_idx is not None and i >= fore_idx:
            continue
        role, text, is_summary = turns[i]
        if role != 'user':
            continue
        for rad in text.splitlines():
            stripped = rad.strip()
            for bet in beteckningar:
                if bet in nyckelord:
                    continue
                if stripped.lower().startswith(bet.lower() + ':'):
                    after = stripped[len(bet) + 1:].strip()
                    if after:
                        kw = [w.strip() for w in after.replace(',', ' ').split() if w.strip()]
                        if kw:
                            nyckelord[bet] = kw
    return nyckelord


def _kontrollera_rubrikrad(rapport, beteckningar):
    """Kontrollerar att varje beteckning har en rubrikrad.

    En rubrikrad ar en rad dar beteckningen forekommer forst
    (med valfritt Markdown-#-prefix): tex '## G1' eller 'G1 —'.
    HEAD undantas.
    Returnerar lista med beteckningar som saknar rubrikrad.
    """
    saknar = []
    for bet in sorted(beteckningar - {'HEAD'}):
        pattern = r'(?m)^#{0,3}\s*' + re.escape(bet) + r'\b'
        if not re.search(pattern, rapport):
            saknar.append(bet)
    return saknar


def _kontrollera_nyckelordskrav(rapport_sokbar, beteckningar, nyckelord):
    """Kontrollerar att varje betecknings-sektion innehaller minst ett nyckelord.

    Nyckelord per beteckning fran `nyckelord`-dict (se _hitta_prompt_nyckelord).
    Returnerar lista med (beteckning, nyckelordslista) for sektioner utan matchning.
    """
    kandidater = beteckningar - {'HEAD'}
    positions = []
    for bet in kandidater:
        pattern = r'\b' + re.escape(bet) + r'\b'
        m = re.search(pattern, rapport_sokbar, re.IGNORECASE)
        if m:
            positions.append((m.start(), bet))
    positions.sort()
    fel = []
    for i, (start, bet) in enumerate(positions):
        if bet not in nyckelord:
            continue
        end = positions[i + 1][0] if i + 1 < len(positions) else len(rapport_sokbar)
        sektion = rapport_sokbar[start:end].lower()
        if not any(kw.lower() in sektion for kw in nyckelord[bet]):
            fel.append((bet, nyckelord[bet]))
    return fel


def _hitta_fraga_utanfor_kodblock(text):
    '''Returnera forsta raden som slutar med '?' utanfor kodblock, eller None.'''
    i = 0
    in_block = False
    rader = text.splitlines()
    for rad in rader:
        if rad.lstrip().startswith('```'):
            in_block = not in_block
            continue
        if in_block:
            continue
        stripped = rad.rstrip()
        if stripped.endswith('?'):
            return stripped
    return None


def _kontrollera_inga_fragor(turns, rapport_idx):
    '''Fran och med rapport_idx: ingen assistant-rad far sluta med '?' utanfor kodblock.'''
    for i in range(rapport_idx, len(turns)):
        role, text, _is_summary = turns[i]
        if role != 'assistant':
            continue
        fraga = _hitta_fraga_utanfor_kodblock(text)
        if fraga:
            return fraga
    return None


_RE_SESSION_FORSTA_RAD = re.compile(r'^Session\s+(\d+[a-z]?)\b', re.IGNORECASE)


def _hitta_sessionsnummer(turns, fore_idx=None):
    for i in range(len(turns) - 1, -1, -1):
        if fore_idx is not None and i >= fore_idx:
            continue
        role, text, _is_summary = turns[i]
        if role != 'user':
            continue
        for line in text.splitlines():
            if line.strip():
                m = _RE_SESSION_FORSTA_RAD.match(line.strip())
                if m:
                    return m.group(1)
                break
    return None


def _status_md_har_session(status_text, sessionsnummer):
    pattern = r'(?m)^#{1,3}\s.*Session\s+' + re.escape(sessionsnummer) + r'(?![0-9a-zA-Z])'
    return bool(re.search(pattern, status_text))


def _kontrollera_status_md(turns, rapport_idx):
    if os.environ.get('STARTKLART_SKIP_STATUS_CHECK', '').lower() in ('1', 'true') \
            and os.environ.get('PYTEST_CURRENT_TEST'):
        return None
    sess_nr = _hitta_sessionsnummer(turns, fore_idx=rapport_idx)
    if not sess_nr:
        return None
    status_path = os.environ.get('STARTKLART_STATUS_PATH') or os.path.normpath(
        os.path.join(os.path.dirname(__file__), '..', '..', 'STATUS.md')
    )
    try:
        with open(status_path, 'r', encoding='utf-8') as f:
            status_text = f.read()
    except Exception:
        return 'STATUS.md saknar Session %s (kan inte lasa %s).' % (sess_nr, status_path)
    if not _status_md_har_session(status_text, sess_nr):
        return 'STATUS.md saknar Session %s.' % sess_nr
    return None


def _logg_forsta_rad_tid(log_path):
    try:
        with open(log_path, 'r', encoding='utf-8', errors='replace') as f:
            for line in f:
                m = re.match(r'^# (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z) ', line)
                if m:
                    return m.group(1)
                break
    except Exception:
        return None
    return None


def _kontrollera_granskningskrav(sessionsnummer, log_path):
    """Granskningskrav: output/granskning/<NNN>.md ska finnas och vara nyare an loggens forsta rad."""
    if not sessionsnummer:
        return 'Granskningskrav: sessionsnummer saknas, kan ej slaa upp granskningsfil.'
    rot = os.environ.get('STARTKLART_REPO') or os.path.normpath(
        os.path.join(os.path.dirname(__file__), '..', '..')
    )
    granska_fil = os.path.join(rot, 'output', 'granskning', sessionsnummer + '.md')
    if not os.path.exists(granska_fil):
        return ('Granskningskrav: %s saknas. Kor scripts/granska.py efter kodandringarna.'
                % granska_fil)
    log_tid = _logg_forsta_rad_tid(log_path)
    if log_tid:
        import datetime
        try:
            tid = datetime.datetime.strptime(log_tid, '%Y-%m-%dT%H:%M:%SZ')
            tid = tid.replace(tzinfo=datetime.timezone.utc).timestamp()
        except Exception:
            tid = None
        if tid is not None:
            mt = os.path.getmtime(granska_fil)
            if mt < tid:
                return ('Granskningskrav: %s ar aldre an loggens forsta rad (%s). '
                        'Kor om scripts/granska.py efter kodandringarna.' % (granska_fil, log_tid))
    return None


_RE_FALLET_TID = re.compile(r'^-\s+(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\b')


def _las_fallna_tider(granska_fil):
    """Lasa tidsstamplar fran FALLNA KOMMANDON-sektionen i granskningsfilen.

    Returnerar lista av tidsstamplar i ordning. Tom lista om sektionen saknas
    eller innehaller '(inga)'.
    """
    try:
        with open(granska_fil, 'r', encoding='utf-8') as f:
            text = f.read()
    except Exception:
        return []
    rader = text.splitlines()
    tider = []
    i_sektion = False
    for rad in rader:
        if rad.startswith('## FALLNA KOMMANDON'):
            i_sektion = True
            continue
        if i_sektion:
            if rad.startswith('## '):
                break
            m = _RE_FALLET_TID.match(rad)
            if m:
                tider.append(m.group(1))
    return tider


def _kontrollera_fallkrav(rapport, granska_fil):
    """Kontrollerar att varje tid i FALLNA KOMMANDON star i rapporten.

    Returnerar felmeddelande eller None.
    """
    tider = _las_fallna_tider(granska_fil)
    if not tider:
        return None
    saknade = [t for t in tider if t not in rapport]
    if saknade:
        return 'Rapporten saknar fallna kommandon: %s' % ', '.join(saknade)
    return None


def _kontrollera_utloggningskrav(rapport):
    """Kontrollerar att rapporten innehaller 'Utloggad' + kodblock med URL/reload.

    Returnerar felmeddelande eller None.
    """
    rapport_lower = rapport.lower()
    if 'utloggad' not in rapport_lower:
        return ('Utloggningskrav: rapport saknar "Utloggad". '
                'Bekrafta utloggning fran ByggR-sessionen och inkludera reload-URL i kodblock.')

    # Hitta positionen for 'utloggad' och kontrollera att ett kodblock finns i narheten
    pos = rapport_lower.find('utloggad')
    # Sok kodblock inom 500 tecken efter 'utloggad'
    segment = rapport[pos:pos + 500]
    if '```' not in segment and '```' not in rapport[max(0, pos - 300):pos]:
        return ('Utloggningskrav: rapport saknar kodblock med reload-URL nara "Utloggad". '
                'Inkludera t.ex. ```\n<reload-url>\n``` direkt efter utloggningsbekraftelsen.')
    return None


def _kontrollera(turns):
    rapport_idx, rapport = _sista_avslutsrapport(turns)
    if not rapport:
        return None

    rapportrad = _hitta_rapportrad(turns, fore_idx=rapport_idx)
    if rapportrad is None:
        return 'Rapportrad saknas i prompten.'
    krav = {'HEAD'}
    krav |= _expandera_beteckningar(rapportrad)

    # A2: kolla om assistenten skrivit en egen Rapportrad:-rad
    ass_rapportrad = None
    for rad in rapport.splitlines():
        if rad.strip().lower().startswith('rapportrad:'):
            ass_rapportrad = rad.strip()
            break

    if ass_rapportrad and rapportrad:
        ass_bet = _expandera_beteckningar(ass_rapportrad)
        prompt_bet = krav - {'HEAD'}
        if ass_bet != prompt_bet:
            extra = sorted(ass_bet - prompt_bet)
            saknas = sorted(prompt_bet - ass_bet)
            delar = []
            if extra:
                delar.append('extra i svar: %s' % ', '.join(extra))
            if saknas:
                delar.append('saknas i svar: %s' % ', '.join(saknas))
            return ('Avslutsrapportens Rapportrad-rad avviker fran promptens. '
                    '%s. Skriv inte om promptens Rapportrad-rad.' % '; '.join(delar))

    # Ta bort assistentens Rapportrad:-rad sa att beteckningar i den raden
    # inte raknars som "hittade" sektioner
    rapport_sokbar = _ta_bort_rapportrad(rapport)

    saknade = []
    for k in sorted(krav):
        pattern = r'\b' + re.escape(k) + r'\b'
        if not re.search(pattern, rapport_sokbar, re.IGNORECASE):
            saknade.append(k)

    if saknade:
        return ('Avslutsrapport saknar: %s. '
                'Komplettera enligt ## Avslutsrapport i CLAUDE.md.' % ', '.join(saknade))

    saknar_kodblock = _kontrollera_kodblock(rapport_sokbar, krav)
    if saknar_kodblock:
        return ('Avslutsrapport saknar kodblock (```) i sektion(er): %s. '
                'Inkludera ra utdata per beteckning.' % ', '.join(saknar_kodblock))

    fraga = _kontrollera_inga_fragor(turns, rapport_idx)
    if fraga:
        return ('Avslutsrapporten eller en senare tur har en fraga: "%s". '
                'Inga fragor efter rapporten.' % fraga[:120])

    # F2: loggkrav
    if _har_marker(turns, 'Loggkrav'):
        log_path = os.environ.get('STARTKLART_KLOG_PATH') or os.path.normpath(
            os.path.join(os.path.dirname(__file__), '..', '..', 'logs', 'k.log')
        )
        logg_fel = _kontrollera_loggkrav(rapport_sokbar, log_path)
        if logg_fel:
            return logg_fel

    # F3: utloggningskrav
    if _har_marker(turns, 'Utloggningskrav'):
        utlogg_fel = _kontrollera_utloggningskrav(rapport_sokbar)
        if utlogg_fel:
            return utlogg_fel

    # Granskningskrav
    if _har_marker(turns, 'Granskningskrav'):
        sess_nr = _hitta_sessionsnummer(turns, fore_idx=rapport_idx)
        log_path = os.environ.get('STARTKLART_KLOG_PATH') or os.path.normpath(
            os.path.join(os.path.dirname(__file__), '..', '..', 'logs', 'k.log')
        )
        grans_fel = _kontrollera_granskningskrav(sess_nr, log_path)
        if grans_fel:
            return grans_fel
        if sess_nr:
            rot = os.environ.get('STARTKLART_REPO') or os.path.normpath(
                os.path.join(os.path.dirname(__file__), '..', '..')
            )
            granska_fil = os.path.join(rot, 'output', 'granskning', sess_nr + '.md')
            fall_fel = _kontrollera_fallkrav(rapport_sokbar, granska_fil)
            if fall_fel:
                return fall_fel

    status_fel = _kontrollera_status_md(turns, rapport_idx)
    if status_fel:
        return status_fel

    # G9: nyckelordskrav
    if _har_marker(turns, 'Nyckelordskrav'):
        saknar_rubrik = _kontrollera_rubrikrad(rapport_sokbar, krav)
        if saknar_rubrik:
            return ('Nyckelordskrav: beteckningar saknar rubrikrad: %s. '
                    'Varje beteckning ska ha en egen rubrikrad (t.ex. ## G1).' % ', '.join(saknar_rubrik))
        bet_krav = krav - {'HEAD'}
        nyckelord = _hitta_prompt_nyckelord(turns, bet_krav, fore_idx=rapport_idx)
        if nyckelord:
            nyckelord_fel = _kontrollera_nyckelordskrav(rapport_sokbar, krav, nyckelord)
            if nyckelord_fel:
                delar = ['%s (krav: %s)' % (bet, '/'.join(kws)) for bet, kws in nyckelord_fel]
                return ('Nyckelordskrav: sektioner saknar nyckelord: %s.' % '; '.join(delar))

    return None


def main():
    if os.environ.get('STOP_HOOK_ACTIVE', '').lower() in ('true', '1'):
        sys.exit(0)

    raw = sys.stdin.read()
    if not raw.strip():
        sys.exit(0)

    try:
        payload = json.loads(raw)
    except Exception:
        sys.exit(0)

    if payload.get('stop_hook_active'):
        sys.exit(0)

    transcript_path = payload.get('transcript_path')
    if not transcript_path:
        print('kontrollera_rapport: transcript_path saknas i payload', file=sys.stderr)
        sys.exit(0)

    try:
        with open(transcript_path, 'r', encoding='utf-8') as f:
            jsonl_text = f.read()
    except Exception as e:
        print('kontrollera_rapport: kan inte lasa %s: %s' % (transcript_path, e), file=sys.stderr)
        sys.exit(0)

    turns = _las_jsonl(jsonl_text)

    if not turns:
        sys.exit(0)

    fel = _kontrollera(turns)
    if fel:
        print(fel, file=sys.stderr)
        sys.exit(2)
    sys.exit(0)


if __name__ == '__main__':
    main()
