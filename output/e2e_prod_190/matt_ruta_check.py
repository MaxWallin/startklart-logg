import os
from playwright.sync_api import sync_playwright

OUT = 'output/e2e_prod_190'
BAS = 'https://startklart.ai'


def _starta(p, kommun='0160'):
    p.evaluate(f"() => {{ startEldstad(); eldFetchKommunkrav('{kommun}'); }}")
    p.wait_for_function('ELD_KOMMUNKRAV !== null', timeout=15000)
    p.evaluate(
        "() => { document.getElementById('eldp2').className = 'wiz-panel active'; "
        "eldLaddaVarumarken(); }"
    )
    p.wait_for_function('ELD_VARUMARKEN && ELD_VARUMARKEN.length > 0', timeout=15000)
    p.evaluate(
        "() => {"
        " var grid = document.getElementById('eld-brand-grid');"
        " var btn = Array.from(grid.querySelectorAll('.brand-card'))"
        "   .find(b => b.textContent === 'Contura');"
        " eldBrandSelect('Contura', btn);"
        "}"
    )
    p.wait_for_function('ELD_MODELLER && ELD_MODELLER.length > 0', timeout=15000)


def _valj(p, namn):
    p.evaluate(
        "(name) => {"
        " var sel = document.getElementById('eld-mod-sel');"
        " for (var i = 0; i < sel.options.length; i++) {"
        "  if (sel.options[i].textContent === name) {"
        "   sel.value = sel.options[i].value;"
        "   eldModChange();"
        "   return;"
        "  }"
        " }"
        "}", namn
    )


def _rader(p):
    titel = p.evaluate(
        "() => document.querySelector('#eld-matt-ruta .matt-ruta-titel').textContent"
    )
    rader = p.evaluate(
        "() => Array.from(document.querySelectorAll('#eld-matt-ruta .matt-ruta-rad'))"
        ".map(r => ({label: r.querySelector('.label').textContent,"
        "            val: r.querySelector('.val').textContent}))"
    )
    fotnot = p.evaluate(
        "() => { var f = document.querySelector('#eld-matt-ruta .matt-ruta-fotnot');"
        " return f ? f.textContent : ''; }"
    )
    return titel, rader, fotnot


def _steg3_nocklinje(p):
    _starta(p, '0160')
    _valj(p, 'i8')
    # fyll rokkanal=befintlig och gatill steg 3
    try:
        p.evaluate("() => { if (window.ELD_RITNING_STATE) { ELD_RITNING_STATE.rokkanal_typ='befintlig'; } }")
    except Exception:
        pass
    v = p.evaluate("() => ({"
                   " eldNockLinje: typeof window.eldNockLinje,"
                   " eldNockHint: !!document.getElementById('eld-nock-hint'),"
                   " eldBeraknaNockLinje: typeof window._eldBeraknaNockLinje"
                   "})")
    return v


with sync_playwright() as pw:
    br = pw.chromium.launch(channel='chrome', headless=True)
    ctx = br.new_context()
    # DESKTOP: 0160 Contura 110
    p = ctx.new_page()
    p.set_viewport_size({'width': 1280, 'height': 900})
    p.goto(BAS, wait_until='networkidle')
    p.wait_for_function('window._KUNDFLODE === true', timeout=10000)
    _starta(p, '0160')
    _valj(p, '110')
    p.locator('#eld-matt-ruta').scroll_into_view_if_needed()
    data_110 = _rader(p)
    p.screenshot(path=os.path.join(OUT, 'matt_ruta.png'), full_page=False)
    _valj(p, 'i41')
    p.wait_for_function(
        "() => document.querySelector('#eld-matt-ruta .matt-ruta-titel') "
        "&& document.querySelector('#eld-matt-ruta .matt-ruta-titel').textContent === 'i41'",
        timeout=5000)
    p.locator('#eld-matt-ruta').scroll_into_view_if_needed()
    data_i41 = _rader(p)
    p.screenshot(path=os.path.join(OUT, 'matt_ruta_utan_vikt.png'), full_page=False)
    # MOBIL 390 Contura 110
    p.set_viewport_size({'width': 390, 'height': 844})
    _valj(p, '110')
    p.wait_for_function(
        "() => document.querySelector('#eld-matt-ruta .matt-ruta-titel') "
        "&& document.querySelector('#eld-matt-ruta .matt-ruta-titel').textContent === '110'",
        timeout=5000)
    p.locator('#eld-matt-ruta').scroll_into_view_if_needed()
    data_mob = _rader(p)
    p.screenshot(path=os.path.join(OUT, 'matt_ruta_mobil.png'), full_page=False)
    p.close()

    # Steg 3 nocklinje
    p = ctx.new_page()
    p.set_viewport_size({'width': 1280, 'height': 900})
    p.goto(BAS, wait_until='networkidle')
    p.wait_for_function('window._KUNDFLODE === true', timeout=10000)
    steg3 = _steg3_nocklinje(p)
    p.close()
    br.close()

print('--- DESKTOP Contura 110 ---')
print(data_110)
print('--- DESKTOP Contura i41 ---')
print(data_i41)
print('--- MOBIL 390 Contura 110 ---')
print(data_mob)
print('--- STEG 3 (0160, Contura i8) ---')
print(steg3)
