# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 11:03:43 2026

@author: Gwage
"""

import numpy as np
from maze_env import make_maze, plot_maze

maze, start = make_maze(n=7, seed=12345)
path = np.array([[3, 3], [2, 3], [1, 3], [1, 2], [1, 1], [2, 1],
[3, 1], [4, 1], [5, 1], [5, 2], [5, 3], [6, 3]])
plot_maze(maze, start, path=path)
fig = plot_maze(maze, start)
