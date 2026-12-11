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

g = FootprintGen('CPS_COIL')


part_w = 10
part_h = 16
part_dia = 10
d_hole = 0.9
d_ann = d_hole * 2.25



g.pinat(3, 0, d_hole, d_ann, '1')
g.pinat(0, -3, d_hole, d_ann, '3')
g.pinat(-3, 0, d_hole, d_ann, '2')

g.outline(-part_w/2, 0, -part_w/2, part_dia/2 + part_h)
g.outline(part_w/2, 0, part_w/2, part_dia/2 + part_h)
g.outline(-part_w/2, part_dia/2 + part_h,
          part_w/2, part_dia/2 + part_h)
g.outlinecirc(0, 0, part_dia/2, 0.2)

g.write()
