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


g = FootprintGen('LED4_50x50CCW')


g.rect_padat(0, 0, 1.0, 1.0, '1')
g.rect_padat(0, -3.2, 1.0, 1.0, '2')
g.rect_padat(-4.4, -3.2, 1.0, 1.0, '3')
g.rect_padat(-4.4, 0, 1.0, 1.0, '4')

ox = 0.4
g.outline(ox, 0.9 - 5, -5 + ox, 0.9- 5, 0.2)
g.outline(ox, 0.9    , -5 + ox, 0.9   , 0.2)

g.outlinecirc(0.85, 0.85, 0.2, 0.2)
g.write()
