
# -*- coding: utf-8 -*-

u'''A pure Python implementation of the U{SwissTopo<https://www.SwissTopo.admin.CH/en/
the-swiss-coordinates-system>} I{LandesVermessung 1995 (LV95)} and I{-1903 (LV03)}
local projections and conversions from and to I{WGS84 or Bessel1841 geodetic} lat-,
longitude and height.
'''
import os.path as os_path
import sys

# _isfrozen    = getattr(_sys, 'frozen', False)
pychlv_abspath = os_path.dirname(os_path.abspath(__file__))  # _sys._MEIPASS + '/pychlv'
_pychlv_       = __package__ or  os_path.basename(pychlv_abspath)

# setting __path__ should ...
__path__ = [pychlv_abspath]
try:  # ... make this import work, ...
    import pychlv.__pygeodesy as _  # noqa: F401
except ImportError:  # ... if it doesn't, extend sys.path to include
    # this very directory such that all public and private sub-modules
    # can be imported (by epydoc, checked by PyChecker, etc.)
    if pychlv_abspath not in sys.path:
        sys.path.insert(0, pychlv_abspath)  # XXX __path__[0]

try:  # PYCHOK pygeodesy
    from pychlv.__pygeodesy import *  # noqa: F403
except (AttributeError, ImportError) as x:
    raise AssertionError(str(x))

from pychlv.chlvs import *  # noqa: F403
from pychlv.chlvTuples import *  # noqa: F403


def _all__init__(*names):  # deleted below
    from pychlv.__pygeodesy import _all__all__  # PYCHOK ...
    _all__all__.extend(names)
    _all__all__[:] = sorted(_all__all__)  # set(_all__all__)
    return _all__all__


def _versions():  # in .__main__, .v_self, .test/bases
    # Get the pychlv, pygeodesy, Python ... versions (C{str}).
    from pychlv.__pygeodesy import _SPACE_, _versions as _pygeodesy_versions  # PYCHOK ...
    v  = __version__.replace('.0', '.')
    l_ = [_pychlv_, v] + _pygeodesy_versions(None)
    return _SPACE_.join(l_)  # PYCHOK shadows?


__all__ = _all__init__('pychlv_abspath')
__version__ = '26.07.17'
# del _all__init__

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
