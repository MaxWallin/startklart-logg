'''Session 283 extra kontroller mot produktion.
Chrome med --no-proxy-server via pw_prod.starta_chrome.
Inga API-anrop; enbart webbgranssnittet.
TLS-verifiering rors aldrig.
'''
import json
import os
import sys
import tempfile
import traceback

HAR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.abspath(os.path.join(HAR, '..', '..'))
sys.path.insert(0, os.path.join(ROT, 'scripts'))

from playwright.sync_api import sync_playwright
from pw_prod import starta_chrome

URL = 'https://startklart.ai'
OUT = os.path.join(ROT, 'output', 'e2e_prod_283', 'extra')
os.makedirs(OUT, exist_ok=True)


def _oppna(p):
    p.goto(URL, wait_until='domcontentloaded', timeout=60000)
    p.wait_for_function(
        '() => typeof startEldstad === \"function\"',
        timeout=20000)
    p.evaluate('() => { startEldstad(); }')
    p.wait_for_function(
        '() => document.getElementById(\"view-eldstad\")'
        ' && !document.getElementById(\"view-eldstad\").classList.contains(\"hidden\")',
        timeout=10000)


def _valj_kommun_0162(p):
    p.evaluate(
        '''() => {
            var s = document.getElementById(\"eld-kommun\");
            for (var i=0;i<s.options.length;i++) {
              if (s.options[i].textContent.trim() === \"Danderyd\") {
                s.value = s.options[i].value;
                s.dispatchEvent(new Event(\"change\", {bubbles:true}));
                return;
              }
            }
        }''')
    p.wait_for_function(
        '() => window.ELD_KOMMUNKRAV !== null', timeout=15000)


def _steg2(p):
    p.evaluate(
        '() => { document.getElementById(\"eld-trakt\").value = \"MENJA\";'
        ' document.getElementById(\"eld-enhet\").value = \"6\"; }')
    p.evaluate('() => eldSearch()')
    p.wait_for_function(
        '() => document.getElementById(\"eldp2\")'
        '.classList.contains(\"active\")', timeout=30000)
    p.wait_for_function(
        '() => window.ELD_VARUMARKEN && window.ELD_VARUMARKEN.length > 0',
        timeout=20000)


def _brand(p, namn):
    p.evaluate(
        '''(n) => {
            var g = document.getElementById(\"eld-brand-grid\");
            var cards = Array.from(g.querySelectorAll(\".brand-card\"));
            var b = cards.find(x => x.textContent.trim() === n);
            if (!b) {
              var mer = document.getElementById(\"eld-brand-mer\");
              if (mer) cards = cards.concat(Array.from(mer.querySelectorAll(\".brand-card\")));
              b = cards.find(x => x.textContent.trim() === n);
            }
            eldBrandSelect(n, b);
        }''', namn)
    p.wait_for_function(
        '() => window.ELD_MODELLER && window.ELD_MODELLER.length > 0',
        timeout=15000)


def _valj_modell(p, modell):
    p.evaluate(
        '''(n) => {
            var s = document.getElementById(\"eld-mod-sel\");
            for (var i=0;i<s.options.length;i++) {
              if (s.options[i].textContent.trim() === n) {
                s.value = s.options[i].value;
                eldModChange();
                return;
              }
            }
        }''', modell)
    p.wait_for_timeout(500)


def _rokror_screenshot(p, path, med_hint):
    sel = '#eld-rokror-wrap'
    r = p.evaluate(
        '''(s) => {
            var w = document.querySelector(s);
            if (!w) return null;
            w.scrollIntoView({block: \"center\"});
            return 1;
        }''', sel)
    p.wait_for_timeout(300)
    # beraknar unionsbox over wrap och hint for att inkludera hint-raden
    bb = p.evaluate(
        '''() => {
            var w = document.getElementById(\"eld-rokror-wrap\");
            var h = document.getElementById(\"eld-rok-hint\");
            var bw = w.getBoundingClientRect();
            if (h && h.offsetWidth > 0) {
              var bh = h.getBoundingClientRect();
              return {t: Math.min(bw.top, bh.top), l: Math.min(bw.left, bh.left),
                      r: Math.max(bw.right, bh.right), b: Math.max(bw.bottom, bh.bottom)};
            }
            return {t: bw.top, l: bw.left, r: bw.right, b: bw.bottom};
        }''')
    p.screenshot(path=path, clip={
        'x': max(0, bb['l'] - 10), 'y': max(0, bb['t'] - 10),
        'width': (bb['r'] - bb['l']) + 20,
        'height': (bb['b'] - bb['t']) + 20})


def _wrap_dold(p):
    return p.evaluate(
        '''() => {
            var w = document.getElementById(\"eld-rokror-wrap\");
            if (!w) return true;
            return w.classList.contains(\"hidden\") || w.offsetHeight === 0;
        }''')


def _justera_klick(p):
    p.evaluate(
        '''() => {
            var a = document.getElementById(\"eld-rokror-justera-lank\");
            if (a) a.click();
        }''')
    p.wait_for_timeout(400)


def _diam_varde(p):
    return p.evaluate(
        '''() => {
            var seg = document.getElementById(\"eld-rokror-seg\");
            var aktiv = seg ? seg.querySelector(\".seg-btn.active\") : null;
            var inp = document.getElementById(\"eld-rokror-diam\");
            return {
              aktiv: aktiv ? (aktiv.dataset.value || \"\") : null,
              inp_value: inp ? inp.value : null,
              forifylld_dold: (document.getElementById(\"eld-rokror-forifylld\").style.display === \"none\"),
              redigering_synlig: (document.getElementById(\"eld-rokror-redigering\").style.display !== \"none\")
            };
        }''')


def _wrap_text(p):
    return p.evaluate(
        '''() => {
            var w = document.getElementById(\"eld-rokror-wrap\");
            if (!w) return null;
            return (w.innerText || w.textContent || \"\").trim();
        }''')


def _hint_box(p):
    return p.evaluate(
        '''() => {
            var h = document.getElementById(\"eld-rok-hint\");
            if (!h) return null;
            if (h.offsetWidth === 0 && h.offsetHeight === 0) return null;
            var b = h.getBoundingClientRect();
            return {t: b.top, l: b.left, w: b.width, h: b.height, text: (h.innerText||\"\").trim()};
        }''')


def _label_box(p):
    return p.evaluate(
        '''() => {
            var w = document.getElementById(\"eld-rokror-wrap\");
            if (!w) return null;
            var l = w.querySelector(\"label\");
            if (!l) return null;
            var b = l.getBoundingClientRect();
            return {t: b.top, l: b.left, w: b.width, h: b.height, text: (l.innerText||\"\").trim()};
        }''')


def _steg3_sektioner_y(p):
    return p.evaluate(
        '''() => {
            function r(id) {
              var e = document.getElementById(id);
              if (!e) return null;
              if (e.offsetWidth === 0 && e.offsetHeight === 0) return null;
              var b = e.getBoundingClientRect();
              var txt = \"\";
              var l = e.querySelector(\".section-label\");
              if (l) txt = (l.innerText||\"\").trim();
              return {t: b.top + window.scrollY, h: b.height, label: txt};
            }
            var ut = {};
            ut.byggval = r(\"eld-cv-bldg-row\");
            ut.vaning = r(\"eld-van-block\");
            ut.rum = r(\"eld-rum-seg\");
            var c = document.getElementById(\"eld-canvas\");
            if (c) {
              var b = c.getBoundingClientRect();
              ut.canvas = {t: b.top + window.scrollY, h: b.height, label: \"canvas\"};
            }
            return ut;
        }''')


def _oppna_steg3_riktigt(p):
    # Beraknar att vara i p2 med alla fallt. Simulera giltig modell for enkelhet.
    # Vi provar bara klicka 'nasta' om det finns. Alternativt, simulera minimal validering.
    p.evaluate(
        '''() => {
            // Fyll minsta satt for att eldGoToPlacering ska acceptera.
            document.querySelectorAll(\"#eld-rokkanal .seg-btn\")[0]
              && document.querySelectorAll(\"#eld-rokkanal .seg-btn[data-value='befintlig']\")[0].click();
        }''')
    p.wait_for_timeout(200)
    try:
        p.evaluate('() => { if (typeof eldGoToPlacering === \"function\") eldGoToPlacering(); }')
    except Exception:
        pass
    # Vanta pa eldp3 active
    try:
        p.wait_for_function(
            '() => document.getElementById(\"eldp3\")'
            ' && document.getElementById(\"eldp3\").classList.contains(\"active\")',
            timeout=15000)
    except Exception:
        pass


def _skott(p, path):
    p.wait_for_timeout(300)
    p.screenshot(path=path, full_page=True)


def kor():
    with sync_playwright() as pw:
        # ----- punkt 1 + 2 + 5 (dator) -----
        br, ctx, teardown = starta_chrome(pw, 'ny_profil')
        try:
            # Dator 1280x900
            p = ctx.new_page()
            p.set_viewport_size({'width': 1280, 'height': 900})
            _oppna(p)
            _valj_kommun_0162(p)
            _steg2(p)
            # Contura 510 Style
            _brand(p, 'Contura')
            _valj_modell(p, '510 Style')
            txt_510 = _wrap_text(p)
            label_510 = _label_box(p)
            hint_510 = _hint_box(p)
            with open(os.path.join(OUT, '510_text_dator.txt'), 'w') as f:
                f.write('wrap_dold=' + str(_wrap_dold(p)) + '\n')
                f.write('text=' + str(txt_510) + '\n')
                f.write('label=' + str(label_510) + '\n')
                f.write('hint=' + str(hint_510) + '\n')
            _rokror_screenshot(p, os.path.join(OUT, 'rokror_510_dator.png'), True)
            # Justera
            _justera_klick(p)
            diam = _diam_varde(p)
            with open(os.path.join(OUT, '510_justera.txt'), 'w') as f:
                f.write('diam=' + str(diam) + '\n')
            _rokror_screenshot(p, os.path.join(OUT, 'rokror_510_justera.png'), False)

            # Jøtul F 305
            _brand(p, 'J\u00f8tul')
            _valj_modell(p, 'F 305')
            dold = _wrap_dold(p)
            with open(os.path.join(OUT, 'jotul_dold.txt'), 'w') as f:
                f.write('wrap_dold=' + str(dold) + '\n')
            p.wait_for_timeout(300)
            p.screenshot(path=os.path.join(OUT, 'rokror_jotul.png'), full_page=False)

            # Contura i20 (ledtexten under rubriken)
            _brand(p, 'Contura')
            _valj_modell(p, 'i20')
            p.wait_for_timeout(400)
            lab = _label_box(p)
            hnt = _hint_box(p)
            with open(os.path.join(OUT, 'i20_hint.txt'), 'w') as f:
                f.write('label=' + str(lab) + '\n')
                f.write('hint=' + str(hnt) + '\n')
                if lab and hnt:
                    f.write('hint_under_label=' + str(hnt['t'] >= lab['t']) + '\n')
            _rokror_screenshot(p, os.path.join(OUT, 'rokror_hint.png'), True)

            # Punkt 4: Steg3 riktigt flode - dator
            _brand(p, 'Contura')
            _valj_modell(p, '510 Style')
            _oppna_steg3_riktigt(p)
            y = _steg3_sektioner_y(p)
            with open(os.path.join(OUT, 'steg3_y_dator.txt'), 'w') as f:
                f.write(json.dumps(y, indent=2) + '\n')
            _skott(p, os.path.join(OUT, 'steg3_dator.png'))
        except Exception as e:
            with open(os.path.join(OUT, 'fel_dator.txt'), 'w') as f:
                f.write(traceback.format_exc())
        finally:
            try:
                teardown()
            except Exception:
                pass

        # ----- iPhone 390x844 -----
        br, ctx, teardown = starta_chrome(pw, 'ny_profil')
        try:
            p = ctx.new_page()
            p.set_viewport_size({'width': 390, 'height': 844})
            _oppna(p)
            _valj_kommun_0162(p)
            _steg2(p)
            _brand(p, 'Contura')
            _valj_modell(p, '510 Style')
            _rokror_screenshot(p, os.path.join(OUT, 'rokror_510_iphone.png'), True)
            _oppna_steg3_riktigt(p)
            y = _steg3_sektioner_y(p)
            with open(os.path.join(OUT, 'steg3_y_iphone.txt'), 'w') as f:
                f.write(json.dumps(y, indent=2) + '\n')
            _skott(p, os.path.join(OUT, 'steg3_iphone.png'))
        except Exception as e:
            with open(os.path.join(OUT, 'fel_iphone.txt'), 'w') as f:
                f.write(traceback.format_exc())
        finally:
            try:
                teardown()
            except Exception:
                pass


if __name__ == '__main__':
    kor()
    print('extra kontroll klar')
