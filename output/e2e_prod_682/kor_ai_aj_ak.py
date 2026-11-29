'''625 (ai), (aj), (ak) - koras separat efter att (a)-(ah) gatt igenom.'''
import io
import json
import os
import sys
import urllib.request
import urllib.error
import zipfile

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, '..', '..'))
from tests._pdf_hjalp import GILTIG_PDF

BAS = 'https://startklart.ai'
NVI3000_ID = '5d2268ef-2d06-467a-b86d-269decc8b6a1'

_PLACEMENT_PER_KOD = {
    '0115': ('10.0', '10.0'),
    '0117': ('5.0', '5.0'),
    '0160': ('5.0', '5.0'),
    '0162': ('5.0', '5.0'),
    '0188': ('5.0', '5.0'),
    '2321': ('5.0', '5.0'),
    '2380': ('5.0', '5.0'),
    '2580': ('14.0', '15.0'),
}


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


def _hamta_zip(cookie, json_res):
    zip_rel = json_res['zip']
    req = urllib.request.Request(BAS + '/files/' + zip_rel)
    req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def _gen_ai(cookie, kod, trakt, block, enhet, med_kh=True, vikt_kg='450',
            rokkanal_typ='utanpaliggande'):
    boundary = '----StartKlart625AiBoundary'
    buf = io.BytesIO()
    def w(b):
        if isinstance(b, str):
            b = b.encode('utf-8')
        buf.write(b)
    px, py = _PLACEMENT_PER_KOD.get(kod, ('5.0', '5.0'))
    fields = {
        'kommun_kod': kod, 'trakt': trakt, 'block': block,
        'enhet': enhet, 'in_detaljplan': 'true',
        'eldstad_typ': 'braskamin', 'antal_vaningar': '1',
        'eldstad_vaning': 'bottenvaning',
        'rokkanal_typ': rokkanal_typ, 'rokkanal_position': '0.5',
        'placement_x': px, 'placement_y': py,
        'tillverkare': 'Testtillverkare', 'modell': 'Testmodell',
        'typ': 'braskamin', 'effekt_kw': '7.0',
        'rokror_diameter_mm': '150', 'rokgas_temp_c': '300',
        'verkningsgrad': '82', 'vikt_kg': vikt_kg,
        'montor_firma': 'Testfirma AB',
        'byggnadstyp_etjanst': 'enbostadshus',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft', 'atgard': 'installation',
        'eldstad_typer': 'braskamin', 'takform': 'sadeltak',
        'vagghojd_m': '2,7', 'taklutning_grader': '27',
        'nockhojd_m': '4,92', 'skorsten_bredd_m': '0,25',
        'sk_produkt_id': NVI3000_ID, 'skorsten_over_nock_m': '1,0',
    }
    for k, v in fields.items():
        w('--' + boundary + '\r\n')
        w('Content-Disposition: form-data; name="%s"\r\n\r\n' % k)
        w(str(v) + '\r\n')
    w('--' + boundary + '\r\n')
    w('Content-Disposition: form-data; name="dop_eldstad"; '
      'filename="dop.pdf"\r\n')
    w('Content-Type: application/pdf\r\n\r\n')
    w(GILTIG_PDF)
    w('\r\n')
    if med_kh:
        w('--' + boundary + '\r\n')
        w('Content-Disposition: form-data; name="konstruktionshandling";'
          ' filename="konstr.pdf"\r\n')
        w('Content-Type: application/pdf\r\n\r\n')
        w(GILTIG_PDF)
        w('\r\n')
    w('--' + boundary + '--\r\n')
    body = buf.getvalue()
    req = urllib.request.Request(BAS + '/api/generate/eldstad', data=body)
    req.add_header('Content-Type',
                    'multipart/form-data; boundary=' + boundary)
    req.add_header('Content-Length', str(len(body)))
    req.add_header('Cookie', cookie)
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            data = r.read()
            return r.status, json.loads(data.decode('utf-8'))
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode('utf-8', 'replace')


def _gen_med_fields(cookie, fields, extra_kh=False, utan_dop_skorsten=False):
    boundary = '----StartKlart625GenBoundary'
    buf = io.BytesIO()
    def w(b):
        if isinstance(b, str):
            b = b.encode('utf-8')
        buf.write(b)
    for k, v in fields.items():
        w('--' + boundary + '\r\n')
        w('Content-Disposition: form-data; name="%s"\r\n\r\n' % k)
        w(str(v) + '\r\n')
    w('--' + boundary + '\r\n')
    w('Content-Disposition: form-data; name="dop_eldstad"; '
      'filename="dop.pdf"\r\n')
    w('Content-Type: application/pdf\r\n\r\n')
    w(GILTIG_PDF)
    w('\r\n')
    w('--' + boundary + '--\r\n')
    body = buf.getvalue()
    req = urllib.request.Request(BAS + '/api/generate/eldstad', data=body)
    req.add_header('Content-Type',
                    'multipart/form-data; boundary=' + boundary)
    req.add_header('Content-Length', str(len(body)))
    req.add_header('Cookie', cookie)
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            data = r.read()
            return r.status, json.loads(data.decode('utf-8'))
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode('utf-8', 'replace')


def main():
    import fitz
    cookie = _login_cookie()
    print('login ok')

    print('\n=== (ai) tung eldstad + konstruktionshandling'
          ' (2580 ERSNAS 18:22, 2321 LIEN 3:18) ===')
    ai_resultat = {}
    for kod, trakt, block, enhet in [
            ('2580', 'ERSN\u00c4S', '18', '22'),
            ('2321', 'LIEN', '3', '18')]:
        print('(ai) %s med KH + vikt=450' % kod)
        st_m, j_m = _gen_ai(cookie, kod, trakt, block, enhet, med_kh=True)
        print('(ai) %s med KH: status=%s' % (kod, st_m))
        assert st_m == 200, '(ai) %s med KH fail: %s' % (kod, str(j_m)[:400])
        zb_m = _hamta_zip(cookie, j_m)
        with open(os.path.join(HAR, 'paket_ai_%s_med.zip' % kod), 'wb') as f:
            f.write(zb_m)
        with zipfile.ZipFile(io.BytesIO(zb_m)) as zf:
            zm_m = sorted(zf.namelist())
            print('(ai) %s zip-filer: %s' % (kod, zm_m))
            kh_filer = [n for n in zm_m if 'Konstruktionshandling' in n]
            assert kh_filer, (
                '(ai) %s zip saknar Konstruktionshandling: %s' % (kod, zm_m))
            namn_kg = next(n for n in zm_m if 'kundguide' in n.lower())
            kg_pdf = zf.read(namn_kg)
        d_kg = fitz.open(stream=kg_pdf, filetype='pdf')
        kg_text = '\n'.join(p.get_text() for p in d_kg)
        d_kg.close()
        with open(os.path.join(HAR, 'kundguide_ai_%s_text.txt' % kod),
                  'w', encoding='utf-8') as f:
            f.write(kg_text)
        assert 'Konstruktionshandling' in kg_text, (
            '(ai) %s kundguide forteckning saknar "Konstruktionshandling":'
            ' %r' % (kod, kg_text[:600]))
        print('(ai) %s med KH OK: zip har %s; kundguide listar'
              ' Konstruktionshandling' % (kod, kh_filer))

        print('(ai) %s UTAN KH + vikt=450' % kod)
        st_u, j_u = _gen_ai(cookie, kod, trakt, block, enhet, med_kh=False)
        print('(ai) %s utan KH: status=%s' % (kod, st_u))
        assert st_u == 200, '(ai) %s utan KH fail: %s' % (kod, str(j_u)[:400])
        varn_u = j_u.get('varningar') or j_u.get('warnings') or []
        saknar_rader = j_u.get('saknade_handlingar') or []
        varn_u_txt = json.dumps(varn_u, ensure_ascii=False)
        saknar_txt = json.dumps(saknar_rader, ensure_ascii=False)
        samlad = varn_u_txt + '\n' + saknar_txt
        assert 'Konstruktionshandling saknas' in samlad, (
            '(ai) %s utan KH saknar "Konstruktionshandling saknas":'
            ' varningar=%r saknade=%r'
            % (kod, varn_u_txt[:400], saknar_txt[:400]))
        print('(ai) %s utan KH OK: "Konstruktionshandling saknas" finns' % kod)
        ai_resultat[kod] = {'med_kh_zip': zm_m,
                              'utan_kh_varn': varn_u_txt[:200]}
    print('(ai) OK: 2580 + 2321 konstruktionshandling')

    print('\n=== (aj) 0160 trakt "LAHALL" (utan prickar) ur LM ===')
    _PX = '10.34'
    _PY = '1.71'
    fields_aj = {
        'kommun_kod': '0160', 'trakt': 'LAHALL', 'block': '12', 'enhet': '9',
        'in_detaljplan': 'true', 'eldstad_typ': 'braskamin',
        'antal_vaningar': '1', 'eldstad_vaning': 'bottenvaning',
        'rokkanal_typ': 'invandig', 'rokkanal_position': '0.5',
        'placement_x': _PX, 'placement_y': _PY,
        'tillverkare': 'Testtillverkare', 'modell': 'Testmodell',
        'typ': 'braskamin', 'effekt_kw': '7.0',
        'rokror_diameter_mm': '150', 'rokgas_temp_c': '300',
        'verkningsgrad': '82', 'vikt_kg': '150',
        'montor_firma': 'Testfirma AB',
        'byggnadstyp_etjanst': 'enbostadshus',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft', 'atgard': 'installation',
        'eldstad_typer': 'braskamin', 'takform': 'sadeltak',
        'vagghojd_m': '2,7', 'taklutning_grader': '27',
        'nockhojd_m': '4,92', 'skorsten_bredd_m': '0,25',
        'sk_produkt_id': NVI3000_ID, 'skorsten_over_nock_m': '1,0',
    }
    aj_status, aj_json = _gen_med_fields(cookie, fields_aj)
    print('(aj) 0160 LAHALL (utan prickar) status=%s' % aj_status)
    aj_fallet = None
    if aj_status != 200:
        aj_fallet = 'generate ej 200 (detail=%s)' % str(aj_json)[:400]
        print('(aj) AVVIKELSE:', aj_fallet)
    else:
        zb_aj = _hamta_zip(cookie, aj_json)
        with open(os.path.join(HAR, 'paket_aj.zip'), 'wb') as f:
            f.write(zb_aj)
        with zipfile.ZipFile(io.BytesIO(zb_aj)) as zf:
            zm_aj = sorted(zf.namelist())
            print('(aj) zip-filer:', zm_aj)
            namn_sit = next((n for n in zm_aj if 'Situationsplan' in n), None)
            namn_kp = next((n for n in zm_aj if 'Kontrollplan' in n), None)
            namn_kg = next((n for n in zm_aj if 'kundguide' in n.lower()), None)
            sit_pdf = zf.read(namn_sit) if namn_sit else None
            kp_pdf = zf.read(namn_kp) if namn_kp else None
            kg_pdf = zf.read(namn_kg) if namn_kg else None
        texter = {}
        for namn, pdf in [('situationsplan', sit_pdf),
                           ('kontrollplan', kp_pdf),
                           ('kundguide', kg_pdf)]:
            if pdf is None:
                texter[namn] = ''
                continue
            d = fitz.open(stream=pdf, filetype='pdf')
            texter[namn] = '\n'.join(p.get_text() for p in d)
            d.close()
            with open(os.path.join(HAR, 'aj_%s_text.txt' % namn),
                      'w', encoding='utf-8') as f:
                f.write(texter[namn])
        fel = []
        for namn, txt in texter.items():
            if not txt:
                fel.append('%s: PDF saknas i zip' % namn)
                continue
            har_a = ('Lah\u00e4ll 12:9' in txt
                      or 'LAH\u00c4LL 12:9' in txt)
            har_a_utan = ('Lahall 12:9' in txt
                           or 'LAHALL 12:9' in txt)
            if not har_a:
                fel.append('%s: saknar "Lahall 12:9" med prickar' % namn)
            if har_a_utan:
                fel.append('%s: innehaller "Lahall" utan prickar' % namn)
        if fel:
            aj_fallet = {'fel': fel}
            print('(aj) AVVIKELSE:', fel)
        else:
            print('(aj) OK: Lahall 12:9 med prickar finns i alla tre')

    print('\n=== (ak) 2321 LIEN 3:18 utan dop_skorsten ===')
    fields_ak = {
        'kommun_kod': '2321', 'trakt': 'LIEN', 'block': '3', 'enhet': '18',
        'in_detaljplan': 'true', 'eldstad_typ': 'braskamin',
        'antal_vaningar': '1', 'eldstad_vaning': 'bottenvaning',
        'rokkanal_typ': 'invandig', 'rokkanal_position': '0.5',
        'placement_x': '5.0', 'placement_y': '5.0',
        'tillverkare': 'Testtillverkare', 'modell': 'Testmodell',
        'typ': 'braskamin', 'effekt_kw': '7.0',
        'rokror_diameter_mm': '150', 'rokgas_temp_c': '300',
        'verkningsgrad': '82', 'vikt_kg': '150',
        'montor_firma': 'Testfirma AB',
        'byggnadstyp_etjanst': 'enbostadshus',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft', 'atgard': 'installation',
        'eldstad_typer': 'braskamin', 'takform': 'sadeltak',
        'vagghojd_m': '2,7', 'taklutning_grader': '27',
        'nockhojd_m': '4,92', 'skorsten_bredd_m': '0,25',
        'skorsten_over_nock_m': '1,0',
    }
    st_ak, j_ak = _gen_med_fields(cookie, fields_ak)
    print('(ak) 2321 utan dop_skorsten status=%s' % st_ak)
    assert st_ak == 200, '(ak) status %s: %s' % (st_ak, str(j_ak)[:400])
    saknade = j_ak.get('saknade_handlingar') or []
    varn = j_ak.get('varningar') or j_ak.get('warnings') or []
    saknade_txt = json.dumps(saknade, ensure_ascii=False)
    varn_txt = json.dumps(varn, ensure_ascii=False)
    samlad_ak = saknade_txt + '\n' + varn_txt
    print('(ak) saknade_handlingar:', saknade_txt[:400])
    print('(ak) varningar:', varn_txt[:400])
    assert 'Prestandadeklaration skorsten saknas' in samlad_ak, (
        '(ak) saknar "Prestandadeklaration skorsten saknas":'
        ' saknade=%r varn=%r' % (saknade_txt[:400], varn_txt[:400]))
    print('(ak) OK: "Prestandadeklaration skorsten saknas" finns')

    with open(os.path.join(HAR, 'ai_aj_ak_resultat.json'),
              'w', encoding='utf-8') as f:
        json.dump({
            'ai': ai_resultat,
            'aj_status': aj_status,
            'aj_fallet': aj_fallet,
            'ak_saknade': saknade,
            'ak_varningar': varn,
        }, f, ensure_ascii=False, indent=2)
    print('\n=== (ai)(aj)(ak) klara ===')


if __name__ == '__main__':
    main()
