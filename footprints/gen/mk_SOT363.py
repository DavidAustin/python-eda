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

g = FootprintGen('SOT363')

p = 0.75
w = 0.5
w2 = 0.4
h = 0.6
py = 1.8

x = 0.0
y = 0.0
for i in range(1,4):
    if i != 2:
        g.rect_padat(x, y, w, h, '%d' % i)
    else:
        g.rect_padat(x, y, w2, h, '%d' % i)
    x += p

x = 2 * p
y = -py
for i in range(4,7):
    if i != 5:
        g.rect_padat(x, y, w, h, '%d' % i)
    else:
        g.rect_padat(x, y, w2, h, '%d' % i)
    x -= p


ox1 = -1.0
oy1 = 0.4
g.outlinecirc(ox1 + 0.3, oy1 - 0.3, 0.05, 0.2)

g.write()
