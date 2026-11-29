import sys
import time
from playwright.sync_api import sync_playwright, TimeoutError as PwTimeoutError

URL = 'https://startklart.ai/'

def prova(channel):
    with sync_playwright() as p:
        try:
            if channel == 'chrome':
                browser = p.chromium.launch(channel='chrome', args=['--no-proxy-server'], headless=True)
            else:
                browser = p.chromium.launch(headless=True)
        except Exception as e:
            return False, 'launch_fail: ' + repr(e)
        try:
            page = browser.new_page()
            t0 = time.time()
            page.goto(URL, wait_until='domcontentloaded', timeout=30000)
            dt = time.time() - t0
            title = page.title()
            return True, 'ok dt=%.2fs title=%r' % (dt, title)
        except PwTimeoutError as e:
            return False, 'timeout: ' + repr(e)
        except Exception as e:
            return False, 'err: ' + repr(e)
        finally:
            browser.close()

print('CHROME:')
ok, msg = prova('chrome')
print(msg)
if ok:
    print('WINNER=chrome')
    sys.exit(0)
print('CHROMIUM:')
ok, msg = prova('chromium')
print(msg)
if ok:
    print('WINNER=chromium')
    sys.exit(0)
print('WINNER=none')
sys.exit(1)
