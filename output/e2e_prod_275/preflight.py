'''Preflight: Chrome med --no-proxy-server mot example.com och startklart.ai.
Rapporterar titel och HTTP-status.
'''
from playwright.sync_api import sync_playwright

URL = ['https://example.com/', 'https://startklart.ai/']

with sync_playwright() as pw:
    br = pw.chromium.launch(headless=True, channel='chrome',
                            args=['--no-proxy-server'])
    ctx = br.new_context()
    page = ctx.new_page()
    for u in URL:
        try:
            resp = page.goto(u, wait_until='domcontentloaded', timeout=30000)
            titel = page.title()
            status = resp.status if resp else None
            print('OK %s status=%s titel=%s' % (u, status, titel))
        except Exception as e:
            print('FEL %s %s' % (u, e))
    br.close()
