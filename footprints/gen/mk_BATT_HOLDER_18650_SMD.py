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

g = FootprintGen("BATT_HOLDER_18650_SMD") 


g.rect_padat(0,  0, 7.0, 10.0, '1')
g.rect_padat(83, 0, 7.0, 10.0, '2')

ow = 79.0
oh = 21.0

cx = 83.0/2
ox1 = cx - ow/2
oy1 = -oh/2
ox2 = ox1 + ow
oy2 = oy1 + oh
g.outline(ox1, oy1, ox2, oy1, 0.15)
g.outline(ox1, oy2, ox2, oy2, 0.15)

g.write()
