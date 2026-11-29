from playwright.sync_api import sync_playwright
import json

URL = 'http://localhost:8000'


def gor(vikt, filnamn):
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 390, 'height': 844})
        ctx.route('**/api/mejl/status', lambda r: r.fulfill(
            status=200, content_type='application/json',
            body=json.dumps({'aktiv': True, 'kundflode': False})))
        p = ctx.new_page()
        p.goto(URL, wait_until='domcontentloaded')
        p.wait_for_function('typeof startEldstad === "function"')
        p.evaluate('() => { startEldstad(); eldWizStep(2); _viktBlurrad = false; eldManualMode(); }')
        p.evaluate(
            '(v) => {\n'
            '  var r = document.querySelector("input[name=rokkanal][value=invandig]");\n'
            '  if (r) { r.checked = true; eldUpdateRokkanal(); }\n'
            '  var e = document.getElementById("eld-vikt");\n'
            '  e.value = String(v); _viktBlurrad = true; e.dispatchEvent(new Event("blur"));\n'
            '  eldUpdateKonstruktionshandling();\n'
            '}', vikt)
        p.wait_for_timeout(1500)
        disp_pre = p.evaluate(
            '() => document.getElementById("eld-konstruktionshandling-sec").style.display')
        if disp_pre != 'none':
            p.locator('#eld-konstruktionshandling-sec').scroll_into_view_if_needed()
        p.screenshot(path=filnamn, full_page=False)
        disp = p.evaluate(
            '() => document.getElementById("eld-konstruktionshandling-sec").style.display')
        print('vikt=' + str(vikt) + ' display=' + repr(disp))
        br.close()


gor(600, '/Users/max/StartKlart/output/korningar/661/eldstad_600kg_invandig.png')
gor(200, '/Users/max/StartKlart/output/korningar/661/eldstad_200kg_invandig.png')
