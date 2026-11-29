# -*- coding: utf-8 -*-
'''Session 376: situationsplan-bilder (nybyggnad for 0160 och rivning).
Skapar PNG direkt via generatorn.'''
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from shapely.geometry import Polygon

from startklart.generators.situationsplan import generate_situationsplan


_UT = os.path.dirname(__file__)


def _bygg_sampel():
    fastighet = {'geometry': Polygon([
        (100000, 200000), (100040, 200000),
        (100040, 200040), (100000, 200040)])}
    bygg_poly = Polygon([
        (100008, 200008), (100020, 200008),
        (100020, 200020), (100008, 200020)])
    byggnader = [{'geometry': bygg_poly}]
    granspunkter = [(100000, 200000), (100040, 200000),
                     (100040, 200040), (100000, 200040)]
    return fastighet, byggnader, bygg_poly, granspunkter


def _nybyggnad():
    fastighet, byggnader, _, gp = _bygg_sampel()
    out = os.path.join(_UT, 'situationsplan_0160.png')
    generate_situationsplan(
        fastighet, byggnader, (100025, 200025),
        granspunkter=gp,
        output_path=out, mode='nybyggnad',
        vagar=[], placement_m=None,
        beteckning='LAHALL 12:9')
    print('situationsplan_0160.png skapad')


def _rivning():
    fastighet, byggnader, bygg, gp = _bygg_sampel()
    out = os.path.join(_UT, 'situationsplan_rivning.png')
    generate_situationsplan(
        fastighet, byggnader, None,
        granspunkter=gp,
        output_path=out, mode='rivning', riva_poly=bygg,
        vagar=[], placement_m=None,
        beteckning='MARUM 8:32')
    print('situationsplan_rivning.png skapad')


if __name__ == '__main__':
    _nybyggnad()
    _rivning()
