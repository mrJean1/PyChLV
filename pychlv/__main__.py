
# -*- coding: utf-8 -*-

u'''Run some C{ChLVa, ChLVe, ChLVr} or C{ChLV forward} or C{- reverse} examples.

Use C{"python -m pychlv -h | --help"} to get the usage options:

C{usage: python3 -m pychlv  [ -h | -help ]  [ -v | --version ]  [ -precision <ndigits> ]}

C{    [ -approximate | -ellipsoidal | -rigorous ] -forward  <lat> <lon> [ <height> ]}

C{    [ -approximate | -ellipsoidal | -rigorous ] -reverse  <Y> <X> [ <h_> ]}
'''
from pychlv import (ChLV, ChLVa, ChLVe, ChLVr, _pychlv_, _versions)
from pychlv.__pygeodesy import _DASH_
from pygeodesy import Lat, Lon, print_, typename

import os
import sys

__all__ = ()
__version__ = '26.07.14'

_prec = 6
_LV   = ChLV(name=typename(ChLV))


def _llh(lat, lon, h=0):  # allow lat, lon as DMS str
    return Lat(lat), Lon(lon), float(h)


def _runx():  # run several examples
    x = 0
    for cmd in ('-v', '--help',
                '-forward 46.015314107 7.74720273 1742.449',  # Zermatt
                '-reverse 623706.01  96020.08 1687.567',
                '-forward 46.878427446 7.466218797 953.0973',  # Zimmerwald
                '-reverse 602030.68 191775.03 897.915',
                '-app -forward 46.878427446 7.466218797 953.0973',  # Zimmerwald
                '-app -reverse 602030.68 191775.03 897.915',
                '-ell -forward 46.878427446 7.466218797 953.0973',  # Zimmerwald
                '-ell -reverse 602030.68 191775.03 897.915',
                '-rig -forward \"47 03 28.95659233\" \"8 29 11.11127154\"',  # Rigi
                '-rig -reverse 2679520.05 1212273.44'):
        cmd = 'python3.14 -m pychlv ' + os.path.join(*cmd.split('/'))
        print_('%', cmd, nl=2)
        x = max(os.system(cmd) // 256, x)
    sys.exit(x)


def _usage(x):
    _t = '    [ -approximate | -ellipsoidal | -rigorous ]'
    print_('usage: python3 -m', _pychlv_, ' [ -h | -help ]',
                                          ' [ -v | --version ]',
                                          ' [ -precision <ndigits> ]')
    print_(_t, '-forward  <lat> <lon> [ <height> ]')
    print_(_t, '-reverse  <Y> <X> [ <h> ]  ')
    sys.exit(x)  # $status


argv = sys.argv[1:]
while argv and argv[0].startswith(_DASH_):  # MCCABE 13
    arg  = argv.pop(0)
    larg = len(arg)
    narg = len(argv)
    if arg == '-h' or ('--help'.startswith(arg) and larg > 2):
        _usage(0)
    elif arg == '-v' or ('--version'.startswith(arg) and larg > 2):
        print_(_versions())
        sys.exit(0)
    elif '-approximate'.startswith(arg) and larg > 1:
        _LV = ChLVa(name=typename(ChLVa))
    elif '-ellipsoidal'.startswith(arg) and larg > 1:
        _LV = ChLVe(name=typename(ChLVe))
    elif '-rigorous'.startswith(arg) and larg > 2:
        _LV = ChLVr(name=typename(ChLVe))
    elif '-precision'.startswith(arg) and larg > 1 and narg > 0:
        try:
            _prec = int(argv.pop(0))
        except ValueError:
            pass

    elif '-forward'.startswith(arg) and larg > 2 and narg > 1:
        f = _LV.forward(*_llh(*argv[:3]))
        print_(f.xyz.toRepr(prec=_prec))
        print_(f.yx2_LV03.toRepr(prec=_prec))
        print_(f.EN2_LV95.toRepr(prec=_prec))
        r = _LV.reverse(f)
        print_(r.latlonheight.toRepr(prec=_prec))
#       print_(f.toRepr(prec=_prec))

    elif '-reverse'.startswith(arg) and larg > 2 and narg > 1:
        r = _LV.reverse(*map(float, argv[:3]))
        print_(r.latlonheight.toRepr(prec=_prec))
        f = _LV.forward(r.lat, r.lon, r.height)
        print_(f.xyz.toRepr(prec=_prec))
        print_(f.yx2_LV03.toRepr(prec=_prec))
        print_(f.EN2_LV95.toRepr(prec=_prec))
#       print_(r.toRepr(prec=_prec))

    elif '-runx'.startswith(arg) and larg > 3:
        _runx()
    else:
        print_('invalid option:', repr(arg))
        _usage(1)


# % python3.14 -m pychlv -v
# pychlv 26.8.18 pygeodesy 26.8.18 Python 3.14.7 64bit arm64 macOS 26.5.2


# % python3.14 -m pychlv --help
# usage: python3 -m pychlv  [ -h | -help ]  [ -v | --version ]  [ -precision <ndigits> ]
#     [ -approximate | -ellipsoidal | -rigorous ] -forward  <lat> <lon> [ <height> ]
#     [ -approximate | -ellipsoidal | -rigorous ] -reverse  <Y> <X> [ <h> ]


# % python3.14 -m pychlv -forward 46.015314107 7.74720273 1742.449
# ChLV(x=23829.020808, y=-104144.910326, z=797.193363)
# ChLV(y_LV03=623829.020808, x_LV03=95855.089674)
# ChLV(E_LV95=2623829.020808, N_LV95=1095855.089674)
# ChLV(lat=46.015314, lon=7.747203, height=1742.449)


# % python3.14 -m pychlv -reverse 623706.01  96020.08 1687.567
# ChLV(lat=46.016933, lon=7.745581, height=2629.545452)
# ChLV(x=23706.01, y=-103979.92, z=1687.567)
# ChLV(y_LV03=623706.01, x_LV03=96020.08)
# ChLV(E_LV95=2623706.01, N_LV95=1096020.08)


# % python3.14 -m pychlv -forward 46.878427446 7.466218797 953.0973
# ChLV(x=2030.680033, y=-8224.970005, z=897.91501)
# ChLV(y_LV03=602030.680033, x_LV03=191775.029995)
# ChLV(E_LV95=2602030.680033, N_LV95=1191775.029995)
# ChLV(lat=46.878427, lon=7.466219, height=953.0973)


# % python3.14 -m pychlv -reverse 602030.68 191775.03 897.915
# ChLV(lat=46.878427, lon=7.466219, height=953.09729)
# ChLV(x=2030.68, y=-8224.97, z=897.915)
# ChLV(y_LV03=602030.68, x_LV03=191775.03)
# ChLV(E_LV95=2602030.68, N_LV95=1191775.03)


# % python3.14 -m pychlv -app -forward 46.878427446 7.466218797 953.0973
# Vector3Tuple(x=2102.764943, y=-8076.743288, z=903.38865)
# ChLVyx2Tuple(y_LV03=602102.764943, x_LV03=191923.256712)
# ChLVEN2Tuple(E_LV95=2602102.764943, N_LV95=1191923.256712)
# LatLon3Tuple(lat=46.878425, lon=7.466222, height=953.095013)


# % python3.14 -m pychlv -app -reverse 602030.68 191775.03 897.915
# LatLon3Tuple(lat=46.877092, lon=7.465276, height=947.625627)
# Vector3Tuple(x=2030.921201, y=-8225.193876, z=897.912715)
# ChLVyx2Tuple(y_LV03=602030.921201, x_LV03=191774.806124)
# ChLVEN2Tuple(E_LV95=2602030.921201, N_LV95=1191774.806124)


# % python3.14 -m pychlv -ell -forward 46.878427446 7.466218797 953.0973
# Vector3Tuple(x=2030.132516, y=-8222.823612, z=903.38865)
# ChLVyx2Tuple(y_LV03=602030.132516, x_LV03=191777.176388)
# ChLVEN2Tuple(E_LV95=2602030.132516, N_LV95=1191777.176388)
# LatLon3Tuple(lat=46.878427, lon=7.466219, height=953.099235)


# % python3.14 -m pychlv -ell -reverse 602030.68 191775.03 897.915
# LatLon3Tuple(lat=46.878408, lon=7.466226, height=947.625627)
# Vector3Tuple(x=2030.68, y=-8224.97, z=897.916936)
# ChLVyx2Tuple(y_LV03=602030.68, x_LV03=191775.03)
# ChLVEN2Tuple(E_LV95=2602030.68, N_LV95=1191775.03)


# % python3.14 -m pychlv -rig -forward "47 03 28.95659233" "8 29 11.11127154"
# Vector3Tuple(x=79520.050001, y=12273.439993, z=-48.257243)
# ChLVyx2Tuple(y_LV03=679520.050001, x_LV03=212273.439993)
# ChLVEN2Tuple(E_LV95=2679520.050001, N_LV95=1212273.439993)
# LatLon3Tuple(lat=47.058043, lon=8.48642, height=0.012933)


# % python3.14 -m pychlv -rig -reverse 2679520.05 1212273.44
# LatLon3Tuple(lat=47.058043, lon=8.48642, height=48.270177)
# Vector3Tuple(x=79520.05, y=12273.44, z=0.012933)
# ChLVyx2Tuple(y_LV03=679520.05, x_LV03=212273.44)
# ChLVEN2Tuple(E_LV95=2679520.05, N_LV95=1212273.44)

# **) MIT License
#
# Copyright (C) 2026-2026 -- mrJean1 at Gmail -- All Rights Reserved.
#
# Permission is hereby granted, free of charge, to any person obtaining a
# copy of this software and associated documentation files (the "Software"),
# to deal in the Software without restriction, including without limitation
# the rights to use, copy, modify, merge, publish, distribute, sublicense,
# and/or sell copies of the Software, and to permit persons to whom the
# Software is furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included
# in all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
# OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.  IN NO EVENT SHALL
# THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR
# OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE,
# ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR
# OTHER DEALINGS IN THE SOFTWARE.
