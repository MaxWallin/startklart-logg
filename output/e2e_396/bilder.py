# -*- coding: utf-8 -*-
'''Session 396: Ta efter-bilder for de fyra UI-andringarna.
Dator 1440x900 dsf 2 och iPhone 390x844.
'''
import os

from playwright.sync_api import sync_playwright

_URL = 'http://localhost:8000'
_OUT = os.path.dirname(os.path.abspath(__file__))

_VP = [
    ('1440', {'width': 1440, 'height': 900}, 2),
    ('390', {'width': 390, 'height': 844}, 3),
]


def _tag(p, filnamn):
    p.screenshot(path=os.path.join(_OUT, filnamn), full_page=True)
    print('wrote', filnamn)


def _bilder(pw, lab, viewport, dsf):
    br = pw.chromium.launch(channel='chrome', headless=True)
    ctx = br.new_context(viewport=viewport, device_scale_factor=dsf)
    p = ctx.new_page()
    p.route('**/unpkg.com/**', lambda r: r.abort())
    p.goto(_URL, wait_until='domcontentloaded', timeout=20000)
    p.wait_for_timeout(1500)
    _tag(p, 'startsida_' + lab + '.png')
    p.evaluate('() => startEldstad()')
    p.wait_for_selector('#eldp1', state='visible')
    p.evaluate(
        '() => {\n'
        '  document.querySelectorAll("#view-eldstad .wiz-panel").forEach('
        'function(el){ el.classList.remove("active"); });\n'
        '  document.getElementById("eldp2").classList.add("active");\n'
        '  var rk = document.querySelector('
        '"input[name=rokkanal][value=invandig]");\n'
        '  if (rk) {\n'
        '    var row = rk.closest("label");\n'
        '    if (row) row.scrollIntoView();\n'
        '  }\n'
        '}')
    _tag(p, 'steg2_rokkanal_' + lab + '.png')
    p.evaluate(
        '() => {\n'
        '  document.querySelectorAll("#view-eldstad .wiz-panel").forEach('
        'function(el){ el.classList.remove("active"); });\n'
        '  document.getElementById("eldp3").classList.add("active");\n'
        '  segSet("eld-antal-van", "2");\n'
        '  if (typeof eldUpdateVaningar === "function") eldUpdateVaningar();\n'
        '  var wrap = document.getElementById("eld-rum-ov-wrap");\n'
        '  if (wrap) wrap.classList.remove("hidden");\n'
        '  var seg = document.getElementById("eld-rum-seg");\n'
        '  if (seg) seg.scrollIntoView();\n'
        '}')
    _tag(p, 'steg3_rumsval_' + lab + '.png')
    br.close()


def _main():
    with sync_playwright() as pw:
        for lab, vp, dsf in _VP:
            _bilder(pw, lab, vp, dsf)


if __name__ == '__main__':
    _main()
