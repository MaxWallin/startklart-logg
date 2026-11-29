'''Preflight variant d: launch_persistent_context med ny tom profil.'''
import os
import sys
HAR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.abspath(os.path.join(HAR, '..', '..'))
sys.path.insert(0, os.path.join(ROT, 'scripts'))
from playwright.sync_api import sync_playwright
from chrome_natprov_varianter import d

URL = ['https://example.com/', 'https://startklart.ai/']

with sync_playwright() as pw:
    br, ctx, close = d(pw)
    page = ctx.new_page()
    for u in URL:
        try:
            resp = page.goto(u, wait_until='domcontentloaded', timeout=30000)
            titel = page.title()
            status = resp.status if resp else None
            print('OK %s status=%s titel=%s' % (u, status, titel))
        except Exception as e:
            print('FEL %s %s' % (u, e))
    close()
