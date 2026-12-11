# Python-EDA
# Copyright (C) 2018 Luke Cole & David Austin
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
import numpy as np

holes = [1.1]

for drill in holes:

    if int(drill) == drill:
        g = FootprintGen('hole%d' % int(drill))
    else:
        g = FootprintGen('hole%d_%d' % (int(drill), int(drill * 10) % 10))
    g.pinat(0, 0, drill, drill * 2, '1')
    g.write()

