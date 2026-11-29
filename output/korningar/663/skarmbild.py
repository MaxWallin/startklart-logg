from playwright.sync_api import sync_playwright
import json

URL = 'http://localhost:8000'


def eldstad_viktbild(vikt, filnamn):
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 390, 'height': 844})
        ctx.route('**/api/mejl/status', lambda r: r.fulfill(
            status=200, content_type='application/json',
            body=json.dumps({'aktiv': True, 'kundflode': False})))
        p = ctx.new_page()
        p.goto(URL, wait_until='domcontentloaded')
        p.wait_for_function('typeof startEldstad === "function"')
        p.evaluate('() => { startEldstad(); eldWizStep(2);'
                   ' _viktBlurrad = false; eldManualMode(); }')
        p.evaluate(
            '(v) => {\n'
            '  var r = document.querySelector('
            '"input[name=rokkanal][value=invandig]");\n'
            '  if (r) { r.checked = true; eldUpdateRokkanal(); }\n'
            '  var e = document.getElementById("eld-vikt");\n'
            '  e.value = String(v); _viktBlurrad = true;'
            ' e.dispatchEvent(new Event("blur"));\n'
            '  eldUpdateKonstruktionshandling();\n'
            '}', vikt)
        p.wait_for_timeout(1500)
        disp_pre = p.evaluate(
            '() => document.getElementById('
            '"eld-konstruktionshandling-sec").style.display')
        if disp_pre != 'none':
            p.locator('#eld-konstruktionshandling-sec'
                      ).scroll_into_view_if_needed()
        p.screenshot(path=filnamn, full_page=False)
        disp = p.evaluate(
            '() => document.getElementById('
            '"eld-konstruktionshandling-sec").style.display')
        print('vikt=' + str(vikt) + ' display=' + repr(disp))
        br.close()


def steg3_hjalptext(filnamn):
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 390, 'height': 844})
        ctx.route('**/api/mejl/status', lambda r: r.fulfill(
            status=200, content_type='application/json',
            body=json.dumps({'aktiv': False, 'kundflode': True})))
        p = ctx.new_page()
        p.goto(URL, wait_until='domcontentloaded')
        p.evaluate(
            '() => {\n'
            '  startEldstad();\n'
            '  _KUNDFLODE = true;\n'
            '  document.getElementById("eldp3").className = '
            '"wiz-panel active";\n'
            '  eldLocalCoords = [[0,0],[12.4,0],[12.4,8.7],[0,8.7]];\n'
            '  eldBW = 12.4; eldBH = 8.7;\n'
            '  eldInnerCoords = [[0.3,0.3],[12.1,0.3],[12.1,8.4],'
            '[0.3,8.4]];\n'
            '  _eldHelaHusetVy();\n'
            '  eldPlacement = { x: 2.0, y: 4.35 };\n'
            '  eldRiktningGrad = 0.0;\n'
            '  eldZonerSvar = { innervagg_finns: "", sidor: [],'
            ' brannbar: "", innervagg_avstand_m: {} };\n'
            '  eldDrawCanvas();\n'
            '  eldZonerRender();\n'
            '}')
        p.evaluate('() => {'
                   ' var b = document.querySelector('
                   '"[data-ifinns=\\"ja\\"]");'
                   ' if (b) b.click(); }')
        p.wait_for_function(
            '() => {'
            ' var el = document.querySelector('
            '"[data-isida-hjalp=\\"1\\"]");'
            ' if (!el) return false;'
            ' var r = el.getBoundingClientRect();'
            ' return r.width > 0 && r.height > 0; }',
            timeout=5000)
        el = p.query_selector('[data-isida-hjalp="1"]')
        if el:
            el.scroll_into_view_if_needed()
        p.screenshot(path=filnamn, full_page=False)
        info = p.evaluate(
            '() => {'
            ' var el = document.querySelector('
            '"[data-isida-hjalp=\\"1\\"]");'
            ' if (!el) return null;'
            ' var r = el.getBoundingClientRect();'
            ' return {text: el.textContent, w: r.width, h: r.height}; }')
        print('steg3_hjalptext=' + repr(info))
        br.close()


eldstad_viktbild(
    600, '/Users/max/StartKlart/output/korningar/663/eldstad_600kg_invandig.png')
eldstad_viktbild(
    200, '/Users/max/StartKlart/output/korningar/663/eldstad_200kg_invandig.png')
steg3_hjalptext(
    '/Users/max/StartKlart/output/korningar/663/steg3_hjalptext_iphone_kf.png')
