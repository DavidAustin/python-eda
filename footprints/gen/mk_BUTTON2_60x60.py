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

g = FootprintGen('BUTTON2_60x60')


padw = (11.20 - 7)/2
padh = 1.4
part_w = 11.20 - padw
part_h = 4.5

g.rect_padat(0, 0, padw, padh, '1')
g.rect_padat(part_w, 0, padw, padh, '1')
g.rect_padat(0, -part_h, padw, padh, '2')
g.rect_padat(part_w, -part_h, padw, padh, '2')

g.write()
