'''Rendera F-01 och F-02 for befintlig och ny invandig till PNG.'''
import io
import os
import pymupdf

from startklart.generators.fasadritning import rita_fasadritning


def _bas(**kw):
    bas = dict(kommunnamn='T\u00e4by',
               beteckning='T\u00e4by Lah\u00e4ll 12:9',
               langd_m=12.4, bredd_m=8.7, takform='sadeltak',
               vagghojd_m=2.75, nockhojd_m=4.92,
               skorsten_x_m=6.2, skorsten_y_m=4.35)
    bas.update(kw)
    return bas


def _dump(d, prefix, outdir):
    pdf, _, _ = rita_fasadritning(d)
    doc = pymupdf.open(stream=pdf, filetype='pdf')
    for idx in (0, 1):
        pix = doc[idx].get_pixmap(dpi=120)
        namn = prefix + '_F-0' + str(idx + 1) + '.png'
        pix.save(os.path.join(outdir, namn))
    doc.close()


def main():
    outdir = os.path.join('output', 'korningar', '642b')
    os.makedirs(outdir, exist_ok=True)
    _dump(_bas(rokkanal_typ='befintlig',
                befintlig_skorsten_hojd_over_tak_m=1.5),
          'befintlig', outdir)
    _dump(_bas(rokkanal_typ='invandig', skorsten_over_nock_m=1.0),
          'ny_invandig', outdir)
    print('OK')


if __name__ == '__main__':
    main()
