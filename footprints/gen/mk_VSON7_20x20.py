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


g = FootprintGen('VSON7_20x20')

soldering_ext = 0.3

for i in range(4):
    g.rect_padat(0 - soldering_ext, 0.5*i, 0.6 + soldering_ext, 0.25,
                 '%d' % (i+1))

x = 0.9 + 0.45
y = 1.5*0.5 + 0.6
for i in range(3):
    g.rect_padat(x + soldering_ext, y, 1.5 + soldering_ext, 0.3, '%d' % (i+5))
    y -= 0.6


g.outlinecirc(-soldering_ext, -0.6, 0.2, 0.2)
g.write()
