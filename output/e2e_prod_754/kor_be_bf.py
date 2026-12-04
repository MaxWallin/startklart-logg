'''682 (be) Serverad static/js/eldstad.js?v=20261128a:
status 200, farre an 50 radbrytningar, bytes < 75 % av kallfilens bytes
i repot, innehaller 'eldUpdateRokkanal' och 'startEldstad' och
'eldFetchKommunkrav'.
(bf) Alla 13 filer i static/js/ serveras med 200 och har farre an 50
radbrytningar. Serverad / innehaller v=20261128a och inte 20261127k.
'''
import json
import os
import urllib.error
import urllib.request

BAS = 'https://startklart.ai'
HAR = os.path.dirname(os.path.abspath(__file__))
CACHEVERSION = '20261202b'
GAMMAL_V = '20261128a'

JS_FILER = [
    'admin_dop.js', 'api.js', 'attefall.js', 'byggval.js', 'eldstad.js',
    'kommuner.js', 'map.js', 'pilot.js', 'pilotkoder.js', 'rivning.js',
    'solceller.js', 'ui.js', 'wizard.js',
]


def _get(url):
    req = urllib.request.Request(url)
    try:
        with urllib.request.urlopen(req, timeout=30) as svar:
            return svar.status, svar.read()
    except urllib.error.HTTPError as fel:
        return fel.code, fel.read()


def main():
    print('=== (be) serverad eldstad.js ===')
    url = BAS + '/js/eldstad.js?v=' + CACHEVERSION
    st, body = _get(url)
    assert st == 200, '(be) status=%s' % st
    radbrytningar = body.count(b'\n')
    kallfil = os.path.join(HAR, '..', '..', 'static', 'js', 'eldstad.js')
    kall_bytes = os.path.getsize(kallfil)
    text = body.decode('utf-8', errors='replace')
    har_eldupdate = 'eldUpdateRokkanal' in text
    har_start = 'startEldstad' in text
    har_eldfetch = 'eldFetchKommunkrav' in text
    assert radbrytningar < 50, '(be) radbrytningar=%s (forvantat < 50)' % radbrytningar
    assert len(body) < 0.75 * kall_bytes, \
        '(be) bytes=%s >= 75%% av kall (%s)' % (len(body), kall_bytes)
    assert har_eldupdate, "(be) saknar 'eldUpdateRokkanal'"
    assert har_start, "(be) saknar 'startEldstad'"
    assert har_eldfetch, "(be) saknar 'eldFetchKommunkrav'"
    print('(be) OK: status=200 radbrytningar=%d bytes=%d kallbytes=%d kvot=%.2f'
          % (radbrytningar, len(body), kall_bytes, len(body) / kall_bytes))
    print("(be) OK: innehaller 'eldUpdateRokkanal', 'startEldstad', 'eldFetchKommunkrav'")

    print()
    print('=== (bf) alla 13 js-filer + serverad / ===')
    resultat_bf = {}
    for namn in JS_FILER:
        u = BAS + '/js/' + namn + '?v=' + CACHEVERSION
        st2, body2 = _get(u)
        rb = body2.count(b'\n')
        assert st2 == 200, '(bf) %s status=%s' % (namn, st2)
        assert rb < 50, '(bf) %s radbrytningar=%s' % (namn, rb)
        resultat_bf[namn] = {'status': st2, 'radbrytningar': rb,
                             'bytes': len(body2)}
        print('(bf) %s OK: status=200 radbrytningar=%d bytes=%d'
              % (namn, rb, len(body2)))
    assert len(JS_FILER) == 13, 'Antal js-filer %d' % len(JS_FILER)

    st_idx, body_idx = _get(BAS + '/')
    assert st_idx == 200, '(bf) GET / status=%s' % st_idx
    text_idx = body_idx.decode('utf-8', errors='replace')
    har_ny = ('v=' + CACHEVERSION) in text_idx
    har_gammal = ('v=' + GAMMAL_V) in text_idx
    assert har_ny, "(bf) serverad / saknar v=%s" % CACHEVERSION
    assert not har_gammal, "(bf) serverad / har kvar v=%s" % GAMMAL_V
    print('(bf) OK: serverad / innehaller v=%s och saknar v=%s'
          % (CACHEVERSION, GAMMAL_V))

    resultat = {
        'be': {
            'status': st, 'radbrytningar': radbrytningar,
            'bytes': len(body), 'kall_bytes': kall_bytes,
            'kvot': len(body) / kall_bytes,
            'har_eldUpdateRokkanal': har_eldupdate,
            'har_startEldstad': har_start,
            'har_eldFetchKommunkrav': har_eldfetch,
        },
        'bf': resultat_bf,
        'index': {'status': st_idx,
                  'har_ny_v': har_ny, 'har_gammal_v': har_gammal},
    }
    with open(os.path.join(HAR, 'be_bf_resultat.json'), 'w',
              encoding='utf-8') as f:
        json.dump(resultat, f, ensure_ascii=False, indent=2)
    print()
    print('(be)+(bf) klara, sparat i be_bf_resultat.json')


if __name__ == '__main__':
    main()
