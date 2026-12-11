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

g = FootprintGen("DFN8_50_60")

w = 0.61
h = 1.27
px = 1.27

y = 0.0
x = 0.0
for i in range(1,4):
    g.rect_padat(x, y, w, h, 'S')
    x += px

g.rect_padat(x, y, w, h, 'G')
    
y = -0.82 - 3.81 - 0.71 
x = 3 * px
for i in range(5,9):
    g.rect_padat(x, y, w, h, 'D')
    x -= px

g.rect_padat(1.5*px, -h/2-0.82-3.81/2, 4.42, 3.81, 'D')

g.write()
