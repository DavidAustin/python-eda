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

g = FootprintGen("TO220GDS_HEATSINK_20x14") 

px = 2.54
d = 2.0
dh = 1.0
g.pinat(0,    0, dh, d, 'G', {'square' : 1})
g.rect_padat(0,    0, d, 1.5*d, 'G')
g.pinat(px,   0, dh, d, 'D')
g.padat(px,    0, d, 1.5*d, 'D')
g.pinat(2*px, 0, dh, d, 'S')
g.padat(2*px,    0, d, 1.5*d, 'S')

g.rect_padat(px, -12, 14, 20, 'D')
g.pinat(px, -12 - 3.3, 3.5, 5, 'D') 
g.write()
