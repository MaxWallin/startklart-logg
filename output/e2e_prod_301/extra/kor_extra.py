'''XL punkt 1-2: startsida utan/med kod + eldstad/rivning steg 1.'''
import pathlib

from playwright.sync_api import sync_playwright

BAS = 'https://startklart.ai'
UT = pathlib.Path(__file__).resolve().parent
KODFIL = pathlib.Path(__file__).resolve().parents[3] / 'lokal_hemligt' / 'pilotkod_e2e.txt'
KOD = KODFIL.read_text(encoding='utf-8').strip()
IPHONE = {'width': 390, 'height': 844}


def _startsida(page):
    page.goto(BAS + '/', wait_until='domcontentloaded', timeout=30000)
    page.wait_for_selector('#view-cats', state='visible', timeout=20000)
    page.wait_for_timeout(1500)


def _mata_in_kod(page):
    page.goto(BAS + '/', wait_until='domcontentloaded', timeout=30000)
    page.wait_for_selector('#pilot-kodruta', state='visible', timeout=20000)
    page.fill('#pilot-input', KOD)
    page.click('#pilot-form button[type="submit"]')
    page.wait_for_timeout(2500)


def _skott(ctx, viewport, namn, fn):
    page = ctx.new_page()
    if viewport:
        page.set_viewport_size(viewport)
    fn(page)
    bild = UT / namn
    page.screenshot(path=str(bild), full_page=True)
    page.close()
    print('skrev', bild)


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', args=['--no-proxy-server'])

        ctx_utan = br.new_context()
        _skott(ctx_utan, None, 'startsida_utan_kod_dator.png', _startsida)
        _skott(ctx_utan, IPHONE, 'startsida_utan_kod_iphone.png', _startsida)
        ctx_utan.close()

        ctx = br.new_context()
        page_init = ctx.new_page()
        _mata_in_kod(page_init)
        page_init.close()

        _skott(ctx, None, 'startsida_med_kod_dator.png', _startsida)
        _skott(ctx, IPHONE, 'startsida_med_kod_iphone.png', _startsida)

        def eldstad_steg1(page):
            _startsida(page)
            page.click('[data-pilot-id="eldstad"]')
            page.wait_for_selector('#view-eldstad', state='visible', timeout=15000)
            page.wait_for_timeout(2000)

        _skott(ctx, None, 'eldstad_steg1_dator.png', eldstad_steg1)
        _skott(ctx, IPHONE, 'eldstad_steg1_iphone.png', eldstad_steg1)

        def rivning_steg1(page):
            _startsida(page)
            page.click('[data-pilot-id="rivning"]')
            page.wait_for_selector('#view-rivning', state='visible', timeout=15000)
            page.wait_for_timeout(2000)

        _skott(ctx, None, 'rivning_steg1_dator.png', rivning_steg1)
        _skott(ctx, IPHONE, 'rivning_steg1_iphone.png', rivning_steg1)

        ctx.close()
        br.close()


if __name__ == '__main__':
    main()
