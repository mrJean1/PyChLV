
# -*- coding: utf-8 -*-

u'''(INTERNAL) C{pychlv} access to some private C{pygeodesy} attributes.
'''
_requires = '26.7.7'  # in README.rst, requirements.txt, setup.py


def _PyGeodesy_dir(requires):
    # Adjust sys.path to enable import pygeodesy
    d = None
    try:
        from pygeodesy import version as _v
    except ImportError:
        import os.path as os_path
        import sys  # PYCHOK used!
        _v = 'missing'
        # PYTHONPATH=.../PyChLV for development ONLY
        p = os_path.abspath(__file__)
        p = os_path.dirname(p)  # pychlv_abspath
        p = os_path.dirname(p)  # PyChLV
        p = os_path.dirname(p)  # ../
        g = os_path.join(p, 'PyGeodesy')
        if g != p and g not in sys.path:
            sys.path.insert(0, g)
            try:
                from pygeodesy import version as _v  # PYCHOK redef
                d = g
            except ImportError:
                pass
#           finally:
#               try:
#                   sys.path.remove(g)
#               except ValueError:
#                   pass

    def _t(v):
        return tuple(map(int, v.split('.')))  # _DOT_

    if _v == 'missing' or _t(_v) < _t(requires):
        _v = ' %s, need %s or newer' % (_v, requires)
        raise ImportError('pygeodesy' + _v)

    return d  # or None

_PyGeodesy_dir = _PyGeodesy_dir(_requires)  # PYCHOK path or None

from pygeodesy.basics import _args_kwds_names, _isin  # noqa: F401
from pygeodesy.constants import (_0_01, _0_5, _1_0, _2_0, _60_0,  # noqa: F401
                                 _100_0, _3600_0, _over)  # noqa: F401
from pygeodesy.datums import _WGS84  # noqa: F401
from pygeodesy.dms import latDMS, lonDMS  # noqa: F401
from pygeodesy.ecef import _llhn4, _xyzn4  # noqa: F401
from pygeodesy.errors import _NotImplementedError, _or, _xkwds  # noqa: F401
from pygeodesy.fsums import _floor  # noqa: F401
from pygeodesy.internals import machine, _versions  # noqa: F401
from pygeodesy.interns import (_DASH_, _DOT_, _ELLIPSIS_, _invalid_, # noqa: F401
                               _not_, _SPACE_, _X_, _Y_)  # noqa: F401
from pygeodesy.lazily import _ALL_OTHER
from pygeodesy.ltp import LocalError
from pygeodesy.named import _NamedTuple  # noqa: F401

_not_falsed_ = _or(_not_('falsed'), _invalid_)  # PYCHOK in .chlvs


class ChLVError(LocalError):
    '''Error raised for C{ChLV}, C{ChLVa}, C{ChLVe} or C{ChLVr} or other issues.
    '''
    pass


def _all_OTHER(*objs):  # PYCHOK shared
    # collect all __all__ lists or tuples
    _all = _ALL_OTHER(*objs)
    _all__all__.extend(_all)
    return _all

_all__all__ = []  # PYCHOK in .__init__

__all__ = _all_OTHER(latDMS, lonDMS, machine, ChLVError)
__version__ = '26.07.16'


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
