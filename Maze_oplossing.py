# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 11:03:43 2026

@author: Gwage
"""

import numpy as np
from maze_env import make_maze, plot_maze

maze, start = make_maze(n=7, seed=12345)
#path = np.zeros(0, 0)
plot_maze(maze, start, path=path)
fig = plot_maze(maze, start)
def valid_path(maze, start, path):
    """
    controleren of de afgelegde weg mogelijk is
    """
    length_maze = len(maze)

    if len(path) == 0:
        return False

    if not np.array_equal(path[0], start):
        return False

    row, column = path[-1]

    if not (row == 0 or row == length_maze-1 or
            column == 0 or column == length_maze-1):
        return False

    for row, column in path:
        if row < 0 or row >= length_maze or column < 0 or column >= length_maze:
            return False

        if maze[row, column] == True:
            return False

    for i in range(len(path)-1):
        row1, column1 = path[i]
        row2, column2 = path[i+1]

        if abs(row2-row1) + abs(column2-column1) != 1:
            return False

    return True
# assignment 2
# How to find a valid path?
# first you need to start with locating the begin and end points of the maze
# from there try to take the shortes possible route to the end
# if it can not go straight and has more then one option (besides backwords) 
#store the coördinate as a junction
# move to the next column and try it again.
# if you have to go back to the previous junction then remove the path
#you took and replace it with a wall
# if there are more then 1 possible ways to move (except backwards) always choose upwards
#exit is in the valid_path function

