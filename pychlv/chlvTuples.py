
# -*- coding: utf-8 -*-

u'''Classes L{ChLV9Tuple}, L{ChLVEN2Tuple}, L{ChLVYX2Tuple} and L{ChLVyx2Tuple}.
'''

from pychlv.__pygeodesy import (_X_, _Y_, _ALL_OTHER, _NamedTuple)
from pygeodesy import (Local9Tuple, Meter,
                       Property_RO, property_RO, property_ROver)
__all__ = ()
__version__ = '26.07.16'


class _chlvs(object):  # module
    '''(INTERNAL) Get classes L{ChLV}, L{ChLVe}, L{ChLVe} and C{ChLVr}
       and static methods C{false2} and C{unfalse2}, I{once lazily}.
    '''
    @property_ROver
    def ChLV(self):
        from pychlv.chlvs import ChLV
        return ChLV

    @property_ROver
    def ChLVa(self):
        from pychlv.chlvs import ChLVa
        return ChLVa

    @property_ROver
    def ChLVe(self):
        from pychlv.chlvs import ChLVe
        return ChLVe

    @property_ROver
    def ChLVr(self):
        from pychlv.chlvs import ChLVr
        return ChLVr

_chlvs = _chlvs()  # PYCHOK singleton


class ChLV9Tuple(Local9Tuple):
    '''9-Tuple C{(Y, X, h_, lat, lon, height, ltp, ecef, M)} with I{B{unfalsed} Swiss (Y,
       X, h_)} coordinates and height, all in C{meter}, C{ltp} either a L{ChLV}, L{ChLVa}
       or L{ChLVe} instance and C{ecef} (U{EcefKarney<https://MrJean1.GitHub.io/PyGeodesy/
       docs/pygeodesy.ecef-module.html>} I{at Bern, Ch}), otherwise like U{Local9Tuple
       <https://MrJean1.GitHub.io/PyGeodesy/docs/pygeodesy.ltpTuples.Local9Tuple-class.html>}.
    '''
    _Names_ = (_Y_, _X_, 'h_') + Local9Tuple._Names_[3:]

    @Property_RO
    def E_LV95(self):
        '''Get the B{falsed} I{Swiss E_LV95} easting (C{meter}).
        '''
        return self.EN2_LV95.E_LV95

    @Property_RO
    def EN2_LV95(self):
        '''Get the I{falsed Swiss (E_LV95, N_LV95)} easting and northing (L{ChLVEN2Tuple}).
        '''
        return ChLVEN2Tuple(*_chlvs.ChLV.false2(*self.YX, LV95=True), name=self.name)

    @Property_RO
    def h_LV03(self):
        '''Get the I{Swiss h_} height (C{meter}).
        '''
        return self.h_

    @Property_RO
    def h_LV95(self):
        '''Get the I{Swiss h_} height (C{meter}).
        '''
        return self.h_

    @property_RO
    def isChLV(self):
        '''Is this a L{ChLV}-generated L{ChLV9Tuple}?
        '''
        return type(self.ltp) is _chlvs.ChLV

    @property_RO
    def isChLVa(self):
        '''Is this a L{ChLVa}-generated L{ChLV9Tuple}?
        '''
        return type(self.ltp) is _chlvs.ChLVa

    @property_RO
    def isChLVe(self):
        '''Is this a L{ChLVe}-generated L{ChLV9Tuple}?
        '''
        return type(self.ltp) is _chlvs.ChLVe

    @property_RO
    def isChLVr(self):
        '''Is this a L{ChLVr}-generated L{ChLV9Tuple}?
        '''
        return type(self.ltp) is _chlvs.ChLVr

    @Property_RO
    def N_LV95(self):
        '''Get the B{falsed} I{Swiss N_LV95} northing (C{meter}).
        '''
        return self.EN2_LV95.N_LV95

    @Property_RO
    def x(self):
        '''Get the I{local x, Swiss Y} northing (C{meter}).
        '''
        return self.Y

    @Property_RO
    def x_LV03(self):
        '''Get the B{falsed} I{Swiss x_LV03} northing (C{meter}).
        '''
        return self.yx2_LV03.x_LV03

    @Property_RO
    def y(self):
        '''Get the I{local y, Swiss X} easting (C{meter}).
        '''
        return self.X

    @Property_RO
    def y_LV03(self):
        '''Get the B{falsed} I{Swisss y_LV03} easting (C{meter}).
        '''
        return self.yx2_LV03.y_LV03

    @Property_RO
    def YX(self):
        '''Get the B{unfalsed} easting and northing (L{ChLVYX2Tuple}).
        '''
        return ChLVYX2Tuple(self.Y, self.X, name=self.name)

    @Property_RO
    def yx2_LV03(self):
        '''Get the B{falsed} I{Swiss (y_LV03, x_LV03)} easting and northing (L{ChLVyx2Tuple}).
        '''
        return ChLVyx2Tuple(*_chlvs.ChLV.false2(*self.YX, LV95=False), name=self.name)

    @Property_RO
    def z(self):
        '''Get the I{local z, Swiss h_} height (C{meter}).
        '''
        return self.h_


class ChLVEN2Tuple(_NamedTuple):
    '''2-Tuple C{(E_LV95, N_LV95)} with B{falsed} I{Swiss LV95} easting and
       northing in C{meter (2_600_000, 1_200_000)} and origin at C{Bern, Ch}.
    '''
    _Names_ = ('E_LV95', 'N_LV95')
    _Units_ = ( Meter,    Meter)

    def unfalse2(self):
        '''Return this projection as an B{unfalsed} L{ChLVYX2Tuple}.

           @see: Method L{ChLV.unfalse2} for more information.
        '''
        return _chlvs.ChLV.unfalse2(*self, LV95=True, name=self.name)


class ChLVYX2Tuple(_NamedTuple):
    '''2-Tuple C{(Y, X)} with B{unfalsed} I{Swiss LV95} easting and northing
       in C{meter}.
    '''
    _Names_ = (_Y_,  _X_)
    _Units_ = ChLVEN2Tuple._Units_

    def false2(self, LV95=True):
        '''Return the falsed C{Swiss LV95} or C{LV03} version of the projection.

           @see: Function L{ChLV.false2} for more information.
        '''
        return _chlvs.ChLV.false2(*self, LV95=LV95, name=self.name)


class ChLVyx2Tuple(_NamedTuple):
    '''2-Tuple C{(y_LV03, x_LV03)} with B{falsed} I{Swiss LV03} easting and
       northing in C{meter (600_000, 200_000)} and origin at C{Bern, Ch}.
    '''
    _Names_ = ('y_LV03', 'x_LV03')
    _Units_ = ChLVEN2Tuple._Units_

    def unfalse2(self):
        '''Return this projection as an B{unfalsed} L{ChLVYX2Tuple}.

           @see: Method L{ChLV.unfalse2} for more information.
        '''
        return _chlvs.ChLV.unfalse2(*self, LV95=False, name=self.name)


__all__ += _ALL_OTHER(ChLV9Tuple, ChLVEN2Tuple, ChLVYX2Tuple, ChLVyx2Tuple)

# **) MIT License
#
# Copyright (C) 2016-2026 -- mrJean1 at Gmail -- All Rights Reserved.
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
