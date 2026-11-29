#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''En kalla for vad som ar ett produktionskommando.

Delas av scripts/hooks/sparra_kommando.py (N2) och scripts/granska.py (N4).
'''
import json
import shlex


def _skala(cmd):
    try:
        return shlex.split(cmd)
    except ValueError:
        return cmd.split()


def _ta_bort_k_sh(tokens):
    if len(tokens) >= 2 and tokens[0] == 'bash' and tokens[1] == 'scripts/k.sh':
        tokens = tokens[2:]
    if tokens and tokens[0] == '--ny':
        tokens = tokens[1:]
    return tokens


def _ta_bort_env(tokens):
    while tokens and tokens[0] == 'env':
        i = 1
        while i < len(tokens) and '=' in tokens[i] and not tokens[i].startswith('-'):
            i += 1
        tokens = tokens[i:]
    return tokens


def _dollar_och_backtick_innehall(cmd):
    '''Returnera innehall i $(...) och backticks (ignorerar single-quotes).'''
    out = []
    i = 0
    n = len(cmd)
    sq = False
    while i < n:
        c = cmd[i]
        if sq:
            if c == "'":
                sq = False
            i += 1
            continue
        if c == "'":
            sq = True
            i += 1
            continue
        if c == '\\' and i + 1 < n:
            i += 2
            continue
        if c == '$' and i + 1 < n and cmd[i+1] == '(':
            d = 1
            j = i + 2
            while j < n and d > 0:
                cj = cmd[j]
                if cj == '\\' and j + 1 < n:
                    j += 2
                    continue
                if cj == '(':
                    d += 1
                elif cj == ')':
                    d -= 1
                    if d == 0:
                        break
                j += 1
            out.append(cmd[i+2:j])
            i = j + 1
            continue
        if c == '`':
            j = i + 1
            while j < n and cmd[j] != '`':
                if cmd[j] == '\\' and j + 1 < n:
                    j += 2
                    continue
                j += 1
            out.append(cmd[i+1:j])
            i = j + 1
            continue
        i += 1
    return out


def _segment_ar_produktion(seg):
    tokens = _ta_bort_env(_ta_bort_k_sh(_skala(seg)))
    if not tokens:
        return False
    if tokens[0] in ('ssh', 'scp', 'sftp', 'rsync'):
        return True
    return any(a in ('--apply', '--skicka') for a in tokens[1:])


def _alla_sub_kommandon(cmd):
    out = []
    stack = [cmd]
    seen = set()
    while stack:
        c = stack.pop()
        if not isinstance(c, str) or c in seen:
            continue
        seen.add(c)
        for seg in _dela_segment(c):
            out.append(seg)
            for sub in _dollar_och_backtick_innehall(seg):
                if sub and sub not in seen:
                    stack.append(sub)
            tokens = _ta_bort_env(_ta_bort_k_sh(_skala(seg)))
            if len(tokens) >= 3 and tokens[0] in ('bash', 'sh', 'zsh') and tokens[1] == '-c':
                stack.append(tokens[2])
            elif len(tokens) >= 2 and tokens[0] == 'eval':
                stack.append(' '.join(tokens[1:]))
    return out


def _dela_segment(cmd):
    '''Dela cmd pa ; && || | och radbrytning, utanfor citat och $(...).'''
    out = []
    buf = []
    i = 0
    n = len(cmd)
    q = None
    depth = 0
    while i < n:
        c = cmd[i]
        if q is None:
            if c == '\\' and i + 1 < n:
                buf.append(cmd[i:i+2])
                i += 2
                continue
            if c in ('"', "'"):
                q = c
                buf.append(c)
                i += 1
                continue
            if c == '$' and i + 1 < n and cmd[i+1] == '(':
                depth += 1
                buf.append('$(')
                i += 2
                continue
            if depth > 0:
                if c == '(':
                    depth += 1
                elif c == ')':
                    depth -= 1
                buf.append(c)
                i += 1
                continue
            if c == '\n' or c == ';':
                out.append(''.join(buf))
                buf = []
                i += 1
                continue
            if c == '|':
                out.append(''.join(buf))
                buf = []
                i += 2 if i + 1 < n and cmd[i+1] == '|' else 1
                continue
            if c == '&' and i + 1 < n and cmd[i+1] == '&':
                out.append(''.join(buf))
                buf = []
                i += 2
                continue
            buf.append(c)
            i += 1
            continue
        if c == '\\' and i + 1 < n:
            buf.append(cmd[i:i+2])
            i += 2
            continue
        if c == q:
            q = None
        buf.append(c)
        i += 1
    if buf:
        out.append(''.join(buf))
    return [s.strip() for s in out if s.strip()]


def er_produktionskommando(cmd):
    '''True om cmd (eller nagot inbaddat sub-kommando) ar produktion.'''
    if not isinstance(cmd, str) or not cmd.strip():
        return False
    for seg in _alla_sub_kommandon(cmd):
        if _segment_ar_produktion(seg):
            return True
    return False


def _kanon(cmd):
    tokens = _ta_bort_k_sh(_skala(cmd))
    return ' '.join(tokens)


def _normalisera_rad(rad):
    return ' '.join(_skala(rad))


def kommando_ordagrant_i_prompter(cmd, prompter):
    '''True om cmd forekommer ordagrant i nagon prompt (med/utan k.sh-prefix).

    Bade cmd och promptraden normaliseras med shlex, sa en rad med extra
    citattecken runt argumenten matchar om tokens blir lika.'''
    kanon = _kanon(cmd)
    if not kanon:
        return False
    varianter = {kanon, 'bash scripts/k.sh ' + kanon, 'bash scripts/k.sh --ny ' + kanon}
    for prompt in prompter:
        if not isinstance(prompt, str):
            continue
        for rad in prompt.splitlines():
            r = _normalisera_rad(rad)
            if r in varianter:
                return True
            if r.startswith('bash scripts/k.sh '):
                after = r[len('bash scripts/k.sh '):].lstrip()
                if after.startswith('--ny '):
                    after = after[len('--ny '):].lstrip()
                if after == kanon:
                    return True
    return False


def las_prompter_ur_transcript(path):
    '''Las user-prompter ur ett Claude Code JSONL-transcript.'''
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()
    prompter = []
    for line in text.splitlines():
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
        if msg.get('role') != 'user':
            continue
        content = msg.get('content', [])
        if any(isinstance(b, dict) and b.get('type') == 'tool_result' for b in content):
            continue
        s = ''
        for b in content:
            if isinstance(b, dict) and b.get('type') == 'text':
                s += b.get('text', '')
            elif isinstance(b, str):
                s += b
        if s:
            prompter.append(s)
    return prompter
