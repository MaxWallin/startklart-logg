'''Session 364 FQ punkt 3: verifiera main.css och eldstad.js i produktion.
'''
import re
import sys
import urllib.request

_BAS = 'https://startklart.ai'


def _hamta(sokvag):
    r = urllib.request.urlopen(_BAS + sokvag, timeout=30)
    return r.read().decode('utf-8', 'replace')


def main():
    css = _hamta('/static/css/main.css')
    har_sel = '.eld-innerv-label' in css
    print('main.css innehall:', len(css), 'bytes; .eld-innerv-label=%s' % har_sel)
    if har_sel:
        idx = css.find('.eld-innerv-label')
        snutt = css[idx:idx + 400]
        print('--- snutt ---')
        print(snutt)
        har_pos = re.search(r'\.eld-innerv-label[\s\S]{0,400}position\s*:\s*absolute', css)
        print('position absolute inom 400 tecken=%s' % bool(har_pos))

    js = _hamta('/static/js/eldstad.js')
    print('eldstad.js innehall:', len(js), 'bytes')
    for namn in ['kant_fran_mittpunkt', 'eldstadKant', 'avstandFranKant',
                 'eldKantPos', '_eldKant', 'kantPos', 'kantFran',
                 '_kantPunkt', 'eldKantAvstand', 'kantEldstad',
                 'eldPlacementKant', 'eldKant']:
        if namn in js:
            print('FINNS: %s' % namn)
    # bred sok: hitta kant-funktioner infora 363 jamfort med 360
    for m in re.finditer(r'function\s+(\w*[Kk]ant\w*)\s*\(', js):
        print('funktion kant: %s' % m.group(1))
    for m in re.finditer(r'(\w*[Kk]ant\w*)\s*=\s*function\s*\(', js):
        print('var-funktion kant: %s' % m.group(1))


if __name__ == '__main__':
    main()
