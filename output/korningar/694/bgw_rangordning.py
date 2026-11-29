#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Hamtar antal smahus (BO0104T04) och folkmangd (BefolkningCKM) per kommun
och skriver rangordning.csv. Exkluderar 0180 + redan planerade (11 + 7).'''
import os, sys, csv, json, glob, urllib.request

UT = '/Users/max/StartKlart/output/kartlaggning_694/rangordning.csv'
LOG = '/Users/max/StartKlart/output/kartlaggning_694/rangordning_logg.txt'

EXK_SET = set(['0180',
    '0115', '0117', '0123', '0160', '0162', '0163',
    '0186', '0188', '2321', '2380', '2580',
    '0191', '0139', '0184', '0183', '0114', '0187', '0380'])

LOGG = []
def log(m):
    print(m)
    LOGG.append(m)


def scb_post(url, query):
    body = json.dumps(query).encode('utf-8')
    req = urllib.request.Request(url, data=body,
        headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode('utf-8'))


def hamta_smahus():
    url = 'https://api.scb.se/OV0104/v1/doris/sv/ssd/START/BO/BO0104/BO0104D/BO0104T04'
    meta = json.loads(urllib.request.urlopen(url, timeout=30).read().decode('utf-8'))
    reg = next(v for v in meta['variables'] if v['code'] == 'Region')
    kommuner = [v for v in reg['values'] if len(v) == 4]
    tid = next(v for v in meta['variables'] if v['code'] == 'Tid')
    aret = tid['values'][-1]
    log('BO0104T04: senaste ar = %s, kommuner = %d' % (aret, len(kommuner)))

    query = {
        'query': [
            {'code': 'Region', 'selection': {'filter': 'item', 'values': kommuner}},
            {'code': 'Hustyp', 'selection': {'filter': 'item', 'values': ['SM\u00c5HUS']}},
            {'code': 'Upplatelseform', 'selection': {'filter': 'all', 'values': ['*']}},
            {'code': 'Tid', 'selection': {'filter': 'item', 'values': [aret]}},
        ],
        'response': {'format': 'json'},
    }
    d = scb_post(url, query)
    out = {}
    for rad in d.get('data', []):
        key = rad['key']
        kod = key[0]
        v = rad['values'][0]
        try:
            n = int(v)
        except ValueError:
            n = 0
        out[kod] = out.get(kod, 0) + n
    log('BO0104T04 svar: %d kommuner med data' % len(out))
    return out, aret


def hamta_folkmangd():
    url = 'https://api.scb.se/OV0104/v1/doris/sv/ssd/START/BE/BE0101/BE0101A/BefolkningCKM'
    meta = json.loads(urllib.request.urlopen(url, timeout=30).read().decode('utf-8'))
    reg = next(v for v in meta['variables'] if v['code'] == 'Region')
    kommuner = [v for v in reg['values'] if len(v) == 4]
    tid = next(v for v in meta['variables'] if v['code'] == 'Tid')
    aret = tid['values'][-1]
    log('BefolkningCKM: senaste ar = %s' % aret)

    query = {
        'query': [
            {'code': 'Region', 'selection': {'filter': 'item', 'values': kommuner}},
            {'code': 'Civilstand', 'selection': {'filter': 'item', 'values': ['SC']}},
            {'code': 'Alder', 'selection': {'filter': 'item', 'values': ['TotSA']}},
            {'code': 'Kon', 'selection': {'filter': 'item', 'values': ['TotSa']}},
            {'code': 'ContentsCode', 'selection': {'filter': 'item', 'values': ['000007ME']}},
            {'code': 'Tid', 'selection': {'filter': 'item', 'values': [aret]}},
        ],
        'response': {'format': 'json'},
    }
    d = scb_post(url, query)
    out = {}
    for rad in d.get('data', []):
        kod = rad['key'][0]
        try:
            n = int(rad['values'][0])
        except ValueError:
            n = 0
        out[kod] = n
    log('BefolkningCKM svar: %d kommuner med data' % len(out))
    return out, aret


def las_685():
    out = {}
    for p in sorted(glob.glob('/Users/max/StartKlart/output/kartlaggning_685/*.json')):
        d = json.load(open(p))
        kod = d.get('kod', '')
        if not kod:
            continue
        plat = d.get('plattform', 'okand')
        eldstad = bool(d.get('eldstadsspecifik'))
        niva1 = plat != 'okand' and eldstad
        out[kod] = {'plattform': plat, 'eldstadssida': eldstad, 'niva1_kandidat': niva1}
    log('685: %d kommuner' % len(out))
    return out


def las_kommun_register():
    namn = {}
    with open('/Users/max/StartKlart/config/kommun_register.csv', encoding='utf-8') as f:
        r = csv.DictReader(f)
        for row in r:
            namn[row['kod']] = row.get('namn', '')
    return namn


def main():
    os.makedirs(os.path.dirname(UT), exist_ok=True)
    namn_map = las_kommun_register()
    k685 = las_685()
    smahus, ar_bo = hamta_smahus()
    folk, ar_be = hamta_folkmangd()

    alla = sorted(set(smahus.keys()) | set(folk.keys()) | set(namn_map.keys()))
    log('Unik kodmangd: %d' % len(alla))

    rader = []
    for kod in alla:
        if kod in EXK_SET:
            continue
        n_smahus = smahus.get(kod, 0)
        n_folk = folk.get(kod, 0)
        namn = namn_map.get(kod, '')
        k = k685.get(kod, {})
        rader.append({
            'kod': kod,
            'namn': namn,
            'smahus': n_smahus,
            'folkmangd': n_folk,
            'plattform_685': k.get('plattform', 'okand'),
            'niva1_kandidat_685': 'ja' if k.get('niva1_kandidat') else 'nej',
            'eldstadssida_685': 'ja' if k.get('eldstadssida') else 'nej',
        })

    rader.sort(key=lambda r: (-r['smahus'], r['kod']))

    with open(UT, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter=';')
        w.writerow(['kod', 'namn', 'smahus', 'folkmangd',
                    'plattform_685', 'niva1_kandidat_685', 'eldstadssida_685'])
        for r in rader:
            w.writerow([r['kod'], r['namn'], r['smahus'], r['folkmangd'],
                        r['plattform_685'], r['niva1_kandidat_685'], r['eldstadssida_685']])

    log('CSV -> %s' % UT)
    log('Rader: %d' % len(rader))
    log('BO0104T04 ar=%s, BefolkningCKM ar=%s' % (ar_bo, ar_be))
    log('Topp 5 smahus:')
    for r in rader[:5]:
        log('  %s %s - smahus=%d, folk=%d' % (r['kod'], r['namn'], r['smahus'], r['folkmangd']))

    with open(LOG, 'w', encoding='utf-8') as f:
        f.write('\n'.join(LOGG) + '\n')


if __name__ == '__main__':
    main()
