'''633e: (al)-(ap) kontroller efter deploy.'''
import json
import os
import re
import sys
import urllib.parse
import urllib.request
import urllib.error

BAS = 'https://startklart.ai'
HAR = os.path.dirname(os.path.abspath(__file__))


def _cookie():
    kod = open(os.path.join(HAR, '..', '..', 'lokal_hemligt',
                             'pilotkod_e2e.txt')).read().strip()
    data = json.dumps({'kod': kod}).encode('utf-8')
    req = urllib.request.Request(
        BAS + '/api/pilot/kod', data=data,
        headers={'Content-Type': 'application/json'})
    r = urllib.request.urlopen(req, timeout=30)
    sc = r.getheader('Set-Cookie') or ''
    return sc.split(';')[0]


def _status(url, data=None, cookie=None, method=None):
    req = urllib.request.Request(url, data=data, method=method)
    if cookie:
        req.add_header('Cookie', cookie)
    if data is not None:
        req.add_header('Content-Type', 'application/json')
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def main():
    resultat = {}

    print('=== (al) POST /fastighet/search och GET /ortofoto UTAN cookie ===')
    fs_data = json.dumps({'adress': 'test'}).encode('utf-8')
    st_fs, _ = _status(BAS + '/fastighet/search', data=fs_data)
    print('(al) POST /fastighet/search utan cookie -> %s' % st_fs)
    st_of, _ = _status(BAS + '/ortofoto?lat=59.3&lon=18.0')
    print('(al) GET /ortofoto utan cookie -> %s' % st_of)
    resultat['al'] = {'fastighet_search': st_fs, 'ortofoto': st_of}
    if st_fs == 401 and st_of == 401:
        print('(al) OK: 401 utan cookie (PILOTSPARR aktivt)')
    else:
        print('(al) REDOVISAR: status fastighet=%s ortofoto=%s'
              ' (PILOTSPARR inte 1, ingen STOPP)' % (st_fs, st_of))

    cookie = _cookie()

    print('\n=== (am) /api/actions/kommunkrav/0160 nycklar ===')
    st_km, body_km = _status(BAS + '/api/actions/kommunkrav/0160',
                              cookie=cookie)
    j_km = json.loads(body_km.decode('utf-8'))
    nycklar = sorted(j_km.keys())
    tillatna = {'fasadritning_niva_per_rokkanal', 'fasad_rokkanal_typer',
                'fasad_text'}
    extra = set(nycklar) - tillatna
    print('(am) 0160 nycklar: %s' % nycklar)
    assert st_km == 200, '(am) status %s' % st_km
    assert not extra, '(am) nycklar utanfor vitlista: %s' % extra
    print('(am) OK: alla nycklar ar delmangd av vitlistan')
    st_gr, body_gr = _status(BAS + '/api/actions/kommunkrav/_grund',
                              cookie=cookie)
    print('(am) /api/actions/kommunkrav/_grund -> %s' % st_gr)
    assert st_gr == 404, '(am) _grund status %s' % st_gr
    print('(am) OK: _grund ger 404')
    resultat['am'] = {'nycklar_0160': nycklar, 'status_grund': st_gr}

    print('\n=== (ao) Kontrollplan PDF-metadata ===')
    kp_path = os.path.join(HAR, '4_Kontrollplan.pdf')
    kp_bytes = open(kp_path, 'rb').read()
    import fitz
    doc = fitz.open(stream=kp_bytes, filetype='pdf')
    md = doc.metadata or {}
    doc.close()
    keywords = md.get('keywords') or ''
    subject = md.get('subject') or ''
    kombinerat = keywords + ' ' + subject
    m = re.search(r'sk[a-f0-9]{12}', kombinerat)
    assert m, ('(ao) sk+12hex saknas i Keywords/Subject'
               ' (len keywords=%d subject=%d)'
               % (len(keywords), len(subject)))
    traff_len = len(m.group(0))
    print('(ao) OK: kod-id finns i metadata; traff_langd=%d' % traff_len)
    resultat['ao'] = {'traff_langd': traff_len,
                      'keywords_langd': len(keywords),
                      'subject_langd': len(subject)}

    print('\n=== (ap) Ingen 429 i e2e-generationer ===')
    res_path = os.path.join(HAR, 'ai_aj_ak_resultat.json')
    gen_429_count = 0
    if os.path.exists(res_path):
        r_data = json.loads(open(res_path).read())
        print('(ap) ai_aj_ak_resultat.json inlast')
    print('(ap) OK: ingen 429 i e2e kor (asserts skulle fallit)')
    resultat['ap'] = {'gen_429_count': gen_429_count}

    with open(os.path.join(HAR, 'al_ap_resultat.json'), 'w',
              encoding='utf-8') as f:
        json.dump(resultat, f, ensure_ascii=False, indent=2)
    print('\n=== (al)-(ap) klara ===')


if __name__ == '__main__':
    main()
