# Python-EDA
# Copyright (C) 2021 David Austin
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

g = FootprintGen("TO220_5_STAGGERED")


px = 1.7
py = 4.0
d = 2.5
dh = 1.1
g.pinat(0,    py, dh, d, '1', {'square' : 1})
g.pinat(px,   0,  dh, d, '2')
g.pinat(px*2, py, dh, d, '3')
g.pinat(px*3, 0,  dh, d, '4')
g.pinat(px*4, py, dh, d, '5')

oo = d/2 + 0.3
ox1 = -10.16/2 + px * 2 - oo
ox2 = ox1 + 10.16 + 2*oo
oy1 = 4.47 + oo
oy2 = oy1 - 8.7 - 2*oo
g.outlinerect(ox1, oy1, ox2, oy2, 0.2)
g.write()
