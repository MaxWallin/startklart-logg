'''VT4-skarmbilder for session 288: dator + iPhone 390x844.
Skriver eldanorrtalje i kodrutan, Fortsatt, kontrollerar att rutan
forsvinner, Eldstad-kortet oppnar flodet. Bilder:
  eldanorrtalje_dator.png
  eldanorrtalje_iphone.png
TLS-verifiering ror vi aldrig.
'''
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.abspath(os.path.join(HAR, '..', '..'))
sys.path.insert(0, os.path.join(ROT, 'scripts'))

from playwright.sync_api import sync_playwright


BAS = 'https://startklart.ai'
KOD = 'eldanorrtälje'


def _klicka_fortsatt(page):
    for sel in ['#pilot-skicka', 'button:has-text("Fortsätt")',
                'button:has-text("Spara")']:
        knapp = page.locator(sel)
        if knapp.count() > 0:
            knapp.first.click()
            return sel
    raise RuntimeError('hittar ingen Fortsatt-knapp i kodrutan')


def _kor_variant(pw, namn, viewport):
    br = pw.chromium.launch(headless=True, channel='chrome',
                            args=['--no-proxy-server'])
    ctx = br.new_context(viewport=viewport)
    page = ctx.new_page()
    page.goto(BAS, wait_until='domcontentloaded')
    page.wait_for_timeout(1500)
    kodruta = page.locator('#pilot-kodruta')
    assert kodruta.count() > 0, 'pilot-kodruta saknas pa startsidan'
    page.fill('#pilot-input', KOD)
    sel = _klicka_fortsatt(page)
    page.wait_for_timeout(2500)
    kodruta_syns_efter = kodruta.first.is_visible()
    kort = page.locator('#view-cats .pilot-card:has-text("Eldstad"), '
                        '#view-cats .start-card:has-text("Eldstad")')
    kort_count = kort.count()
    out_png = os.path.join(HAR, 'eldanorrtalje_' + namn + '.png')
    page.screenshot(path=out_png, full_page=True)
    print(namn + ': fortsatt_sel=' + sel +
          ' kodruta_dold_efter=' + str(not kodruta_syns_efter) +
          ' eldstadkort_count=' + str(kort_count))
    if kort_count > 0:
        kort.first.click()
        page.wait_for_timeout(2500)
        view_eldstad = page.locator('#view-eldstad')
        oppen = view_eldstad.count() > 0 and view_eldstad.first.is_visible()
        print(namn + ': eldstad_oppet=' + str(oppen))
    ctx.close()
    br.close()


def main():
    with sync_playwright() as pw:
        _kor_variant(pw, 'dator', {'width': 1280, 'height': 900})
        _kor_variant(pw, 'iphone', {'width': 390, 'height': 844})


if __name__ == '__main__':
    main()
