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

g = FootprintGen('TRANSFORMER8_203x127')


part_w = 22.8 - 2.5*2 - 0.4
part_h = 15.5

x = 0.0
y = 0.0
for i in range(4):
    g.rect_padat(x, y, 2.5, 1.2, str(i+1))
    if i in [0,2]:
        y += 3.81
    else:
        y += 5.08

x = 22.8 - 2.5
y = 12.7
for i in range(4,8):
    g.rect_padat(x, y, 2.5, 1.2, str(i+1))
    if i in [4,6]:
        y -= 3.81
    else:
        y -= 5.08

g.outlinerect(2.5/2 + 0.2, 12.7/2 - part_h/2,
              2.5/2 + 0.2 + part_w, 12.7/2 + part_h/2)
g.outlinecirc(0, -1.5, 0.4, 0.4)

g.write()
