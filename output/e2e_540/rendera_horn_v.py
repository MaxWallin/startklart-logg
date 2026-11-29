'''Session 540: rendera horn_v-fallet ur test_pdf_layout_370 till PNG.'''
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, '..', '..'))

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from shapely.geometry import Polygon

from startklart.generators.planritning_inomhus import _draw_planritning_content
from startklart.rules.placering_zoner import auto_riktning_grad


_LAHALL = [(0.526, 12.181), (0.625, 11.554), (0.0, 10.49),
            (0.324, 8.899), (1.271, 8.228), (2.024, 4.044),
            (1.445, 3.084), (1.831, 1.475), (2.809, 0.745),
            (2.985, 0.0), (10.613, 1.572), (8.188, 13.671),
            (0.526, 12.181)]


def main():
    poly = Polygon(_LAHALL)
    minx, miny, maxx, maxy = poly.bounds
    bw = maxx - minx
    bh = maxy - miny
    disp = [(x - minx, y - miny) for x, y in poly.exterior.coords]
    dp = Polygon(disp)
    cx, cy = 0.9, 11.5
    rg = 150.0
    vgs = {'innervagg_finns': 'ja', 'sidor': ['vanster'],
           'brannbar': 'ja', 'riktning_grad': rg}
    fig = plt.figure(figsize=(10, 10))
    ax = fig.add_axes([0.0, 0.04, 1.0, 0.88])
    _draw_planritning_content(ax, disp, dp, bw, bh, True,
                               (cx - minx, cy - miny), None, 'eldstad', 1,
                               'bottenvaning', 'T', '1', '2',
                               beteckning='T 1:2',
                               rumsnamn='Vardagsrum', vaggsvar=vgs)
    fig.canvas.draw()
    utp = os.path.join(HAR, 'horn_v.png')
    fig.savefig(utp, dpi=200)
    plt.close(fig)
    print('skrev', utp)


if __name__ == '__main__':
    main()
