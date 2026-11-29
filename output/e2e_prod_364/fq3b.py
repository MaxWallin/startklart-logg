'''Session 364 FQ punkt 3: verifiera kant-berakningen fran 363 i prod-eldstad.js.
'''
import urllib.request

_BAS = 'https://startklart.ai'


def _hamta(sokvag):
    r = urllib.request.urlopen(_BAS + sokvag, timeout=30)
    return r.read().decode('utf-8', 'replace')


def main():
    js = _hamta('/static/js/eldstad.js')
    for namn in ['_eldSnapRektTillInre', '_eldHornpunkter',
                 '_eldRektTillSegment', '_eldRiktningForMatning',
                 'eldTvaNarmastaVaggar']:
        har = namn in js
        print('%s = %s' % (namn, har))


if __name__ == '__main__':
    main()
