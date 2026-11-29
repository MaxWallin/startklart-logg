import sys
sys.path.insert(0, '/Users/max/StartKlart')
from tests.test_skorsten_nock_475 import (
    _mocka_bara_karta_och_mejl, _kor_till_fasadsteget,
    _laes_reglagetillstand, _URL)
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    br = pw.chromium.launch(channel='chrome', headless=True)
    ctx = br.new_context(viewport={'width': 1440, 'height': 900})
    p = ctx.new_page()
    _mocka_bara_karta_och_mejl(p)
    try:
        _kor_till_fasadsteget(p, {'width': 1440, 'height': 900})
        s = _laes_reglagetillstand(p)
        extra = p.evaluate('''() => ({
            fvRespCount: (window._fvResp || []).length,
            fvResp: (window._fvResp || []).map(function(r){ return {ok: !!r, meta: r && r.meta, keys: r ? Object.keys(r) : null}; }),
            nvi: (typeof _eldFasadNvi !== 'undefined') ? _eldFasadNvi : 'undef',
            just: (typeof _eldFasadJust !== 'undefined') ? _eldFasadJust : 'undef',
            eldPlacement: (typeof eldPlacement !== 'undefined') ? eldPlacement : 'undef'
        })''')
    finally:
        br.close()

import json
print('=== s ===')
print(json.dumps(s, ensure_ascii=False, indent=2))
print('=== extra ===')
print(json.dumps(extra, ensure_ascii=False, indent=2, default=str))
