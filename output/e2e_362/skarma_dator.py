#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Datorskarmbild for mitt-placering (1280x900).'''
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skarmar import _till_steg2, _valj_contura_i8, _till_steg3, _placera, _svara_ja
import time
from playwright.sync_api import sync_playwright

_UT = os.path.dirname(os.path.abspath(__file__))


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome')
        ctx = br.new_context(viewport={'width': 1280, 'height': 900})
        page = ctx.new_page()
        try:
            _till_steg2(page)
            _valj_contura_i8(page)
            time.sleep(1)
            _till_steg3(page)
            _placera(page, 'mitt')
            _svara_ja(page)
            page.screenshot(path=os.path.join(_UT, 'steg3_mitt_dator.png'),
                            full_page=True)
            print('OK steg3_mitt_dator.png')
        finally:
            ctx.close()
            br.close()


if __name__ == '__main__':
    main()
