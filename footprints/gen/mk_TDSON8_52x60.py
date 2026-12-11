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

g = FootprintGen("TDSON8_52x60")

w = 0.85
h = 0.5
w2 = 0.8
h2 = 0.6

py = 0.77 + 0.5
px = 1.25 + w/2 + 4.55 - w2/2


g.rect_padat(0,    0, w, h, 'S')
g.rect_padat(0,   py, w, h, 'S')
g.rect_padat(0, 2*py, w, h, 'S')
g.rect_padat(0, 3*py, w, h, 'G')

g.rect_padat(px,    0, w2, h2, 'D')
g.rect_padat(px,   py, w2, h2, 'D')
g.rect_padat(px, 2*py, w2, h2, 'D')
g.rect_padat(px, 3*py, w2, h2, 'D')

g.rect_padat(px - 4.55/2, 1.5 * py, 4.55 - w2+0.05, 4.41, 'D')

g.write()
