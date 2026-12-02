'''Mat tiden for POST /api/eldstad/fasad_forhandsvisning (5 korningar).'''
import json
import time
import urllib.parse
import urllib.request


_URL = 'http://localhost:8000/api/eldstad/fasad_forhandsvisning'
_POLY = [[100000.0, 200000.0], [100012.4, 200000.0],
         [100012.4, 200008.7], [100000.0, 200008.7]]

_fields = {
    'kommun_kod': '0160',
    'beteckning': 'LAHALL 12:9',
    'rokkanal_typ': 'invandig',
    'polygon_json': json.dumps(_POLY),
    'placement_x': '6.0',
    'placement_y': '4.0',
    'takform': 'sadeltak',
    'vagghojd_m': '2.5',
    'taklutning_grader': '27',
}


def _en(payload):
    return urllib.parse.urlencode(payload).encode('utf-8')


def _kor_en():
    data = _en(_fields)
    req = urllib.request.Request(
        _URL, data=data, method='POST',
        headers={'Content-Type': 'application/x-www-form-urlencoded'})
    t0 = time.monotonic()
    resp = urllib.request.urlopen(req, timeout=15)
    body = resp.read()
    dt = time.monotonic() - t0
    j = json.loads(body.decode('utf-8'))
    png_bytes = len(j.get('png_base64', '')) * 3 // 4
    return dt, resp.status, png_bytes


def main():
    ts = []
    for i in range(5):
        dt, st, nb = _kor_en()
        ts.append(dt)
        print('%d: %.3f s  status=%d  png=%d bytes' % (i + 1, dt, st, nb))
    ts_s = sorted(ts)
    print('median=%.3f  max=%.3f  min=%.3f' % (
        ts_s[len(ts_s) // 2], max(ts), min(ts)))


if __name__ == '__main__':
    main()
