'''665: (aw) POST /api/eldstad/konstruktionshandling (401 utan cookie, 3 utfall
med e2e-cookie, matcha fixture). (ax) serverad eldstad.js saknar ELD_TUNG_ELDSTAD_KG,
'vikt > ', 'Ur registret'; serverad index.html saknar 'Registret svarar inte' och
'Min modell finns inte i registret' och innehaller 'Produktinformationen kan inte laddas'.
'''
import json
import os
import re
import sys
import urllib.error
import urllib.request

BAS = 'https://startklart.ai'
HAR = os.path.dirname(os.path.abspath(__file__))

CACHEVERSION = '20261127i'


def _login_cookie():
    kod = open(os.path.join(HAR, '..', '..', 'lokal_hemligt',
                            'pilotkod_e2e.txt')).read().strip()
    data = json.dumps({'kod': kod}).encode('utf-8')
    req = urllib.request.Request(
        BAS + '/api/pilot/kod', data=data,
        headers={'Content-Type': 'application/json'})
    r = urllib.request.urlopen(req, timeout=30)
    sc = r.getheader('Set-Cookie') or ''
    return sc.split(';')[0]


def _post_kh(cookie, vikt_kg, rokkanal_typ, tung_eldstad=None):
    body = {'vikt_kg': vikt_kg, 'rokkanal_typ': rokkanal_typ,
            'tung_eldstad': tung_eldstad}
    data = json.dumps(body).encode('utf-8')
    req = urllib.request.Request(
        BAS + '/api/eldstad/konstruktionshandling', data=data,
        headers={'Content-Type': 'application/json'})
    if cookie:
        req.add_header('Cookie', cookie)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.loads(r.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        return e.code, None


def _get(url, cookie=None):
    req = urllib.request.Request(url)
    if cookie:
        req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read()


def _hitta_fixture(fixture, vikt_kg, rokkanal_typ, tung_eldstad):
    for post in fixture:
        if (post.get('vikt_kg') == vikt_kg
                and post.get('rokkanal_typ') == rokkanal_typ
                and post.get('tung_eldstad') == tung_eldstad):
            return post
    return None


def main():
    print('\n=== (aw) POST /api/eldstad/konstruktionshandling ===')

    kod_401, _ = _post_kh(None, 600, 'invandig', None)
    print('(aw) utan cookie: status=%s' % kod_401)
    assert kod_401 == 401, '(aw) utan cookie forvantat 401, fick %s' % kod_401
    print('(aw) OK: 401 utan cookie')

    cookie = _login_cookie()
    print('(aw) login ok')

    fixt_sok = os.path.join(HAR, '..', '..', 'tests', 'fixtures',
                            'konstruktionshandling_651.json')
    fixture = json.load(open(fixt_sok, 'r', encoding='utf-8'))

    forvantningar = [
        (600, 'invandig', None, True),
        (200, 'invandig', None, False),
        (200, 'utanpaliggande', None, True),
    ]
    utfall = []
    for vikt_kg, rokkanal_typ, tung_eldstad, forv_visa in forvantningar:
        st, svar = _post_kh(cookie, vikt_kg, rokkanal_typ, tung_eldstad)
        assert st == 200, (
            '(aw) status %s for vikt=%s typ=%s' % (st, vikt_kg, rokkanal_typ))
        print('(aw) vikt=%s typ=%s -> visa=%s text=%r banner=%r' % (
            vikt_kg, rokkanal_typ, svar.get('visa'), svar.get('text'),
            (svar.get('banner_text_okand_vikt') or '')[:60]))
        assert svar.get('visa') is forv_visa, (
            '(aw) visa %s != %s for vikt=%s typ=%s' % (
                svar.get('visa'), forv_visa, vikt_kg, rokkanal_typ))
        assert svar.get('banner_text_okand_vikt'), (
            '(aw) banner_text_okand_vikt saknas i svar for vikt=%s typ=%s'
            % (vikt_kg, rokkanal_typ))
        fpost = _hitta_fixture(fixture, vikt_kg, rokkanal_typ, tung_eldstad)
        assert fpost is not None, (
            '(aw) ingen fixture-rad for vikt=%s typ=%s tung=%s' % (
                vikt_kg, rokkanal_typ, tung_eldstad))
        assert svar.get('visa') == fpost['visa'], (
            '(aw) visa-mismatch mot fixture: %s != %s' % (
                svar.get('visa'), fpost['visa']))
        assert svar.get('text') == fpost['text'], (
            '(aw) text-mismatch mot fixture: %r != %r' % (
                svar.get('text'), fpost['text']))
        utfall.append({'vikt_kg': vikt_kg, 'rokkanal_typ': rokkanal_typ,
                       'tung_eldstad': tung_eldstad, 'visa': svar.get('visa'),
                       'text': svar.get('text'),
                       'banner_text_okand_vikt': svar.get(
                           'banner_text_okand_vikt')})
    print('(aw) OK: 3 utfall matchar fixture')

    print('\n=== (ax) serverad eldstad.js + index.html ===')
    st_js, b_js = _get(BAS + '/js/eldstad.js?v=' + CACHEVERSION)
    assert st_js == 200
    js = b_js.decode('utf-8')
    for forbjuden in ('ELD_TUNG_ELDSTAD_KG', 'vikt > ',
                      'Ur registret'):
        assert forbjuden not in js, (
            '(ax) eldstad.js innehaller forbjuden %r' % forbjuden)
    print('(ax1) OK: eldstad.js saknar '
          "'ELD_TUNG_ELDSTAD_KG', 'vikt > ', 'Ur registret'")

    st_h, b_h = _get(BAS + '/', cookie)
    assert st_h == 200
    html = b_h.decode('utf-8')
    for forbjuden in ('Registret svarar inte',
                      'Min modell finns inte i registret'):
        assert forbjuden not in html, (
            '(ax) index.html innehaller forbjuden %r' % forbjuden)
    assert 'Produktinformationen kan inte laddas' in html, (
        "(ax) index.html saknar 'Produktinformationen kan inte laddas'")
    print('(ax2) OK: index.html saknar gamla text, har ny')

    out = {'aw_utfall': utfall, 'ax': 'OK'}
    with open(os.path.join(HAR, 'aw_ax_resultat.json'), 'w',
              encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print('\n(aw)+(ax) klara, sparat i aw_ax_resultat.json')


if __name__ == '__main__':
    main()
