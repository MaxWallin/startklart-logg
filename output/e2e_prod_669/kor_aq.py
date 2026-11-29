'''636 (aq): for 11 pilotkommuner - jamfor kommunkrav-nycklar och zip-fillistor mot 633e.'''
import json
import os
import urllib.request
import urllib.error

BAS = 'https://startklart.ai'
HAR = os.path.dirname(os.path.abspath(__file__))

_KODER = sorted([
    f.replace('.json', '') for f in os.listdir(
        os.path.join(HAR, '..', '..', 'startklart', 'data', 'kommuner'))
    if f.endswith('.json') and not f.startswith('_')
])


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


def _hamta(url, cookie):
    req = urllib.request.Request(url)
    req.add_header('Cookie', cookie)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def main():
    assert len(_KODER) == 11, 'forvantade 11 koder, fick %d: %s' % (
        len(_KODER), _KODER)
    print('(aq) 11 pilotkoder: %s' % _KODER)

    cookie = _cookie()
    f633e = json.load(open(os.path.join(HAR, '..', 'e2e_prod_633e',
                                          'fillistor.json')))
    f636 = json.load(open(os.path.join(HAR, 'fillistor.json')))
    zip633e = {}
    zip636 = {}
    for grp_namn in ('gamla_5', 'nya_3'):
        for k, v in (f633e.get(grp_namn) or {}).items():
            zip633e[k] = v
        for k, v in (f636.get(grp_namn) or {}).items():
            zip636[k] = v
    for k, v in (f633e.get('af') or {}).items():
        zip633e[k] = v.get('zip_filer')
    for k, v in (f636.get('af') or {}).items():
        zip636[k] = v.get('zip_filer')

    saknade_zip = []
    avvikande_zip = []
    kommunkrav_nycklar = {}

    for kod in _KODER:
        st, body = _hamta(BAS + '/api/actions/kommunkrav/' + kod, cookie)
        assert st == 200, '(aq) kommunkrav %s status %s' % (kod, st)
        j = json.loads(body.decode('utf-8'))
        kommunkrav_nycklar[kod] = sorted(j.keys())
        print('(aq) %s nycklar: %s' % (kod, kommunkrav_nycklar[kod]))

        fillista_633e = zip633e.get(kod)
        fillista_636 = zip636.get(kod)
        if fillista_633e is None:
            saknade_zip.append(kod)
            continue
        if fillista_636 != fillista_633e:
            avvikande_zip.append(
                (kod, fillista_633e, fillista_636))

    for kod in _KODER:
        if kod == '0160':
            tillatna = {'fasadritning_niva_per_rokkanal',
                         'fasad_rokkanal_typer', 'fasad_text'}
            extra = set(kommunkrav_nycklar[kod]) - tillatna
            assert not extra, '(aq) 0160 har nycklar utanfor vitlista: %s' % extra

    print('(aq) saknade zip i 633e (bara nycklar redovisade): %s' % saknade_zip)
    assert not avvikande_zip, '(aq) zip-fillistor skiljer: %s' % avvikande_zip
    print('(aq) OK: alla 11 zip-fillistor identiska med 633e dar de fanns')

    resultat = {
        'koder': _KODER,
        'kommunkrav_nycklar': kommunkrav_nycklar,
        'saknade_zip_i_633e': saknade_zip,
        'zip_fillistor_lika': True,
    }
    with open(os.path.join(HAR, 'aq_resultat.json'), 'w',
              encoding='utf-8') as f:
        json.dump(resultat, f, ensure_ascii=False, indent=2)
    print('(aq) klar, resultat sparat i aq_resultat.json')


if __name__ == '__main__':
    main()
