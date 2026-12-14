# Python-EDA
# Copyright (C) 2026 David Austin
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
# 
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <http://www.gnu.org/licenses/>.


import math
from footprintgen import *


def make_connector(n_pins):
    g = FootprintGen('MPS-%02d-7.70-03-L-V' % n_pins)

    pitch = 5.0
    px = 1.88
    py = 2.54
    
    x = pitch * (n_pins-1)
    for i in range(1,n_pins+1):
        for xo in [0.0, -px]:
            for yo in [0, -py, -2*py]:
                if i == 1:
                    g.pinat(x + xo, yo, 1.04, 2,  i, {'square' : 1})
                else:
                    g.pinat(x + xo, yo, 1.04, 2,  i)
                    
        x -= pitch

    
    g.pinat(pitch * (n_pins-1) + (3.12 + 2.64)/2,
            2.54 - 10.16 + 8, 1.19, 2, '0')
    g.pinat(0 - (3.12 + 2.64)/2 - 1.88,
            2.54 - 10.16 + 8, 1.19, 2, '0')
        
    ow = pitch * n_pins + 7.55 + 0.2
    ox1 = -(7.55+3.12)/2 - 0.1 - 1.88
    ox2 = ox1 + ow
    oh = -10.16
    oy1 = 2.54
    oy2 = oy1 + oh
    g.outlinerect(ox1, oy1, ox2, oy2, 0.1)
    #oy3 = oy2 - 0.3
    #g.outline(ox1, oy3, ox2, oy3, 0.1)
    #oy4 = oy1 + 15
    #outline(f, ox1, oy4, ox2, oy4, 0.1)

    g.write()

for i in range(2,10,2):
    make_connector(i)


