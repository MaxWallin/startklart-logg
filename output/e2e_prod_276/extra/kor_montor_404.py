import json
import os
import requests
BAS = 'https://startklart.ai'
UT = os.path.dirname(os.path.abspath(__file__))
body = {
    'run_id': 'eldstad_test_noexists',
    'kommun_kod': '0160',
    'kund_namn': 'Anna Andersson',
    'kund_epost': 'info@startklart.ai',
    'montor_firma': 'Testfirma AB'
}
r = requests.post(BAS + '/api/mejl/forhandsvisa', json=body, timeout=30)
print('status=%s' % r.status_code)
print('body=%s' % r.text[:400])
r2 = requests.get(BAS + '/', timeout=30)
print('GET / status=%s bytes=%s' % (r2.status_code, len(r2.text)))
import re
m = re.search(r'id=["\']pilot-info["\'][^>]*>([\s\S]{0,500}?)</', r2.text)
if m:
    print('pilot-info text:', m.group(1).strip()[:400])
pilottext = 'Under piloten skickar kunden'
print('pilot text funnes:', pilottext in r2.text)
