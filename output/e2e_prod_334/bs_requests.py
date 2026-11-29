#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''BS2/BS3 via requests mot produktion. Ingen Playwright.
Laser e2e-koden ur lokal_hemligt/pilotkod_e2e.txt och skriver inte ut den.
Skriver paket till output/e2e_prod_334/.
'''
import io
import json
import os
import sys
import zipfile

import requests

HAR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.abspath(os.path.join(HAR, '..', '..'))
BAS = 'https://startklart.ai'


def _lass_e2e_kod():
    p = os.path.join(ROT, 'lokal_hemligt', 'pilotkod_e2e.txt')
    with open(p, encoding='utf-8') as f:
        return f.read().strip()


def _sess_med_cookie():
    s = requests.Session()
    r = s.post(BAS + '/api/pilot/kod',
               json={'kod': _lass_e2e_kod()},
               timeout=15)
    r.raise_for_status()
    j = r.json()
    if not j.get('ok'):
        raise SystemExit('STOPP: /api/pilot/kod ej ok: %s' % j)
    return s


def _skicka(sess, data, namn):
    r = sess.post(BAS + '/api/generate/eldstad', data=data, timeout=180)
    print('STATUS', r.status_code, 'len_json', len(r.content))
    ct = r.headers.get('content-type', '')
    print('content-type', ct)
    if r.status_code != 200:
        print('BODY', r.text[:600])
        raise SystemExit('STOPP %s: HTTP %s' % (namn, r.status_code))
    j = r.json()
    print('run_id', j.get('run_id'), 'zip_bytes', j.get('zip_bytes'),
          'zip_count', j.get('zip_count'))
    zip_rel = j.get('zip')
    print('zip_rel', zip_rel)
    r2 = sess.get(BAS + '/files/' + zip_rel, timeout=60)
    print('ZIP STATUS', r2.status_code, 'len', len(r2.content))
    if r2.status_code != 200:
        print('BODY', r2.text[:200])
        raise SystemExit('STOPP %s: zip HTTP %s' % (namn, r2.status_code))
    utzip = os.path.join(HAR, 'paket_%s.zip' % namn)
    with open(utzip, 'wb') as f:
        f.write(r2.content)
    with zipfile.ZipFile(utzip) as z:
        names = z.namelist()
        print('ZIP', namn, 'size', len(r2.content), 'files', names)
        for n in names:
            info = z.getinfo(n)
            print('  ', info.file_size, n)
    return utzip, j


_CONTURA_I8 = '54a0db16-be2f-4c88-b88f-0d122c5ded0d'


def _bs2_0160(sess):
    data = {
        'kommun_kod': '0160',
        'trakt': 'LAH\u00c4LL',
        'block': '12',
        'enhet': '9',
        'in_detaljplan': 'true',
        'eldstad_typ': 'braskamin',
        'antal_vaningar': '1',
        'eldstad_vaning': 'bottenvaning',
        'rum_namn': 'Vardagsrum',
        'eld_riktning_grad': '0',
        'vagg_bak_finns': 'false',
        'vagg_vanster_finns': 'false',
        'vagg_hoger_finns': 'false',
        'placement_x': '5.3',
        'placement_y': '6.9',
        'rokkanal_typ': 'befintlig',
        'produkt_id': _CONTURA_I8,
        'tillverkare': 'Contura AB',
        'modell': 'i8',
        'typ': 'braskamin',
        'montor_firma': 'Testfirma AB',
        'takform': 'sadeltak',
        'vagghojd_m': '2,7',
        'taklutning_grader': '27',
        'skorsten_over_nock_m': '1,0',
    }
    return _skicka(sess, data, '0160')


def _bs3_0117_margretelund(sess):
    data = {
        'kommun_kod': '0117',
        'trakt': 'MARGRETELUND',
        'block': '13',
        'enhet': '4',
        'in_detaljplan': 'true',
        'eldstad_typ': 'braskamin',
        'antal_vaningar': '2',
        'eldstad_vaning': 'bottenvaning',
        'rum_namn': 'Vardagsrum',
        'rum_overvaning': 'Sovrum',
        'eld_riktning_grad': '270',
        'vagg_vanster_finns': 'false',
        'vagg_hoger_finns': 'false',
        'ytterv_material': 'tra',
        'placement_x': '8.5',
        'placement_y': '3.0',
        'rokkanal_typ': 'ny',
        'rokkanal_fasad': '1',
        'rokkanal_position': '0.3',
        'produkt_id': _CONTURA_I8,
        'tillverkare': 'Contura AB',
        'modell': 'i8',
        'typ': 'braskamin',
        'montor_firma': 'Testfirma AB',
        'takform': 'sadeltak',
        'vagghojd_m': '2,7',
        'taklutning_grader': '27',
        'skorsten_over_nock_m': '1,0',
    }
    return _skicka(sess, data, '0117')


def main():
    sess = _sess_med_cookie()
    _bs2_0160(sess)
    _bs3_0117_margretelund(sess)


if __name__ == '__main__':
    main()
