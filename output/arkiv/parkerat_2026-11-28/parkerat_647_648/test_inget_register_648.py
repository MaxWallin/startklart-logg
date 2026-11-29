# -*- coding: utf-8 -*-
'''Kundsynlig text i static/index.html och static/js/*.js far inte innehalla
formuleringar om att uppgifter kommer ur ett register. HTML-kommentarer
(<!-- ... -->), JS-kommentarer (// och /* ... */) samt variabel-/funktionsnamn
undantas - bara text som kunden ser i webblasaren granskas.'''
import os
import re
import glob

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
_HTML = os.path.join(_ROOT, 'static', 'index.html')
_JS_DIR = os.path.join(_ROOT, 'static', 'js')

_FORBJUDET = [
    'ur registret',
    'fr\u00e5n registret',
    'produktregistret',
]


def _utan_html_kommentarer(html):
    return re.sub(r'<!--.*?-->', '', html, flags=re.DOTALL)


def _js_strangar_och_text(src):
    utan_block = re.sub(r'/\*.*?\*/', '', src, flags=re.DOTALL)
    utan_rad = re.sub(r'//[^\n]*', '', utan_block)
    delar = []
    for m in re.finditer(r"'((?:\\.|[^'\\])*)'", utan_rad):
        delar.append(m.group(1))
    for m in re.finditer(r'"((?:\\.|[^"\\])*)"', utan_rad):
        delar.append(m.group(1))
    for m in re.finditer(r'`((?:\\.|[^`\\])*)`', utan_rad):
        delar.append(m.group(1))
    return '\n'.join(delar)


def test_index_html_saknar_register_text():
    with open(_HTML, 'r', encoding='utf-8') as f:
        html = f.read()
    text = _utan_html_kommentarer(html).lower()
    for frag in _FORBJUDET:
        assert frag.lower() not in text, (
            'static/index.html innehaller kundsynlig text: ' + repr(frag)
        )


def test_js_saknar_register_text_i_strangar():
    filer = sorted(glob.glob(os.path.join(_JS_DIR, '*.js')))
    assert filer, 'inga js-filer hittades i static/js/'
    for sokvag in filer:
        with open(sokvag, 'r', encoding='utf-8') as f:
            src = f.read()
        text = _js_strangar_och_text(src).lower()
        for frag in _FORBJUDET:
            assert frag.lower() not in text, (
                os.path.relpath(sokvag, _ROOT)
                + ' innehaller kundsynlig text i strangliteral: '
                + repr(frag)
            )
