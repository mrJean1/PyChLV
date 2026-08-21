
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
    import pychlv.__pygeodesy as __pygeodesy  # noqa: F401
except ImportError:  # ... if not, extend sys.path
    if pychlv_abspath not in sys.path:
        sys.path.insert(0, pychlv_abspath)
    import pychlv.__pygeodesy as __pygeodesy  # noqa: F401

import pychlv.chlvs as _chlvs # noqa: F401
import pychlv.chlvTuples as _chlvTuples  # noqa: F401

__all__ = __pygeodesy._ALL_STAR(_pychlv_, _chlvs, _chlvTuples, __pygeodesy)
__version__ = '26.08.18'

del _chlvs, _chlvTuples, os_path, sys


def _versions(**sep):  # in .__main__, ..test/bases
    # Get the pychlv, pygeodesy, Python ... versions (C{str}).
    return __pygeodesy._versions(pychlv=__version__, **sep)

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
