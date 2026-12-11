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

g = FootprintGen('CAP_ELECT_130_130')

part_w = 13
part_h = 13

pad_x = 6
pad_y = 1.6

off_x = 1.5

g.rect_padat(off_x, 0, pad_x, pad_y, "1")
g.rect_padat(off_x+pad_x+4, 0, pad_x, pad_y, "2")

ox1 = 0.0
oy1 = -part_h / 2.0
ox2 = ox1 + part_w
oy2 = oy1 + part_h

g.outline(ox1, oy1, ox2, oy1, 0.1)
g.outline(ox1, oy2, ox2, oy2, 0.1)

g.outlineplus(ox1 - 1.0, -pad_y)

g.write()
