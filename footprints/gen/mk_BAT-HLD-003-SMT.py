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

g = FootprintGen('BAT-HLD-003-SMT')



g.padat(0, 0, 17.9, 17.9, '2', {'nopaste': 1})


g.rect_padat(-31.5/2 + 5.7/2, 0, 5.7, 6.1, '1')
g.rect_padat(31.5/2 - 5.7/2, 0, 5.7, 6.1, '1')

oy = -5.1/2 - 7.9
oy2 = -9.4/2
g.outline(-4, oy, 4, oy, 0.1)
g.outline(-4, oy, -21.1/2, oy2, 0.1)
g.outline(4, oy, 21.1/2, oy2, 0.1)


g.outline(-2, -oy, 2, -oy, 0.1)


g.write()
