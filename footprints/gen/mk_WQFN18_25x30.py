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


g = FootprintGen('WQFN18_25x30')

soldering_ext = 0.3
ph = 0.625
pw = 0.2

ow = 3.0 + 0.15
oh = 2.5 + 0.15

g.rect_padat(-1.313 - soldering_ext/2, -0.85, 0.775 + soldering_ext, 0.2, '1')
g.rect_padat(-1.025, -1.1 - soldering_ext/2, 0.2, 0.7 + soldering_ext, '1')

for i in range(3):
    g.rect_padat(-1.388 - soldering_ext/2, -0.4 + i * 0.4,
                 0.6 + soldering_ext, 0.2,
                 '%d' % (i+2))


g.rect_padat(-1.313 - soldering_ext/2, 0.85, 0.775 + soldering_ext, 0.2, '5')
g.rect_padat(-1.025, 1.1 + soldering_ext/2, 0.2, 0.7 + soldering_ext, '5')


g.rect_padat(-0.625, 1.15 + soldering_ext/2, 0.2, 0.619 + soldering_ext, '6')
g.rect_padat(-0.225, 1.15 + soldering_ext/2, 0.2, 0.619 + soldering_ext, '7')
g.rect_padat( 0.175, 0.95 + soldering_ext/2, 0.2, 1.0 + soldering_ext, '8')
g.rect_padat( 0.575, 0.95 + soldering_ext/2, 0.2, 1.0 + soldering_ext, '9')


g.rect_padat(1.288 + soldering_ext/2, 0.85, 0.825 + soldering_ext, 0.2, '10')
g.rect_padat(0.975, 1.1 + soldering_ext/2, 0.2, 0.7 + soldering_ext, '10')

for i in range(3):
    g.rect_padat(1.4 + soldering_ext/2, 0.4 - i * 0.4,
                 0.6 + soldering_ext, 0.2,
                 '%d' % (i+11))


g.rect_padat(1.288 + soldering_ext/2, -0.85, 0.825 + soldering_ext, 0.2, '14')
g.rect_padat(0.975, -1.1 - soldering_ext/2, 0.2, 0.7 + soldering_ext, '14')

g.rect_padat( 0.575, -0.95 - soldering_ext/2, 0.2, 1.0 + soldering_ext, '15')
g.rect_padat( 0.175, -0.95 - soldering_ext/2, 0.2, 1.0 + soldering_ext, '16')
g.rect_padat(-0.225, -0.95 - soldering_ext/2, 0.2, 1.0 + soldering_ext, '17')
g.rect_padat(-0.625, -1.141 - soldering_ext/2, 0.2, 0.619 + soldering_ext, '18')


ol = 0.2
g.outline(-ow/2, -oh/2, -ow/2, -oh/2 + ol, 0.15)
g.outline(-ow/2, -oh/2, -ow/2 + ol, -oh/2, 0.15)

g.outline(-ow/2, oh/2, -ow/2, oh/2 - ol, 0.15)
g.outline(-ow/2, oh/2, -ow/2 + ol, oh/2, 0.15)

g.outline(ow/2, -oh/2, ow/2, -oh/2 + ol, 0.15)
g.outline(ow/2, -oh/2, ow/2 - ol, -oh/2, 0.15)

g.outline(ow/2, oh/2, ow/2, oh/2 - ol, 0.15)
g.outline(ow/2, oh/2, ow/2 - ol, oh/2, 0.15)


g.outlinecirc(-1.7, -1.6, 0.1, 0.15)
g.write()
