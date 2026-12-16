
# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 15:28:27 2026

@author: Gwage
"""

import numpy as np
import matplotlib.pyplot as plt
import time
from maze_env import make_maze, plot_maze


def find_end(maze):
    rows = len(maze)
    columns = len(maze[0])

    for row in range(rows):
        for column in range(columns):
            is_edge = (
                row == 0
                or row == rows - 1
                or column == 0
                or column == columns - 1
            )

            if is_edge and maze[row][column] == 0:
                return (row, column)

    return None


def short_distance(start, end):
    row1, column1 = start
    row2, column2 = end

    distance = abs(row1 - row2) + abs(column1 - column2)

    return distance


def way_out(maze, start):
    end = find_end(maze)

    path = [tuple(start)]
    visited = {tuple(start)}

    while len(path) > 0:
        row, column = path[-1]
        valid_actions = []

        if (row, column) == end:
            return np.array(path)

        possible_actions = [
            (row - 1, column),
            (row, column + 1),
            (row + 1, column),
            (row, column - 1)
        ]

        for i in possible_actions:
            r, c = i

            if r >= 0 and r < len(maze) and c >= 0 and c < len(maze[0]):
                if maze[r, c] == 0:
                    if i not in visited:
                        valid_actions.append(i)

        if len(valid_actions) > 0:

            distances = []

            for i in valid_actions:
                distance = short_distance(i, end)
                distances.append(distance)

            index = distances.index(min(distances))
            next_step = valid_actions[index]

            path.append(next_step)
            visited.add(next_step)

        else:
            path.pop()

    return None


def valid_path(maze, start, path):
    """
    Controleren of de afgelegde weg mogelijk is
    """

    length_maze = len(maze)

    if path is None or len(path) == 0:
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


# Timing the algorithm

sizes = [21, 31, 41, 51, 61, 81, 101, 151, 201]
seeds = [1, 2, 3, 4, 5]

average_times = []

for n in sizes:

    execution_times = []

    for seed in seeds:

        maze, start = make_maze(n=n, seed=seed)

        start_time = time.perf_counter()

        path = way_out(maze, start)

        end_time = time.perf_counter()

        execution_time = end_time - start_time
        execution_times.append(execution_time)

        if not valid_path(maze, start, path):
            print("Invalid path:", n, seed)

    average_time = np.mean(execution_times)
    average_times.append(average_time)

    print("Maze size:", n)
    print("Average execution time:", average_time, "seconds")
    print()


# Plot of the average execution time

plt.figure()
plt.plot(sizes, average_times, 'o-')
plt.xlabel("Maze size (n)")
plt.ylabel("Average execution time (seconds)")
plt.title("Execution time of way_out")
plt.grid()
plt.show()


# Power law fit: t = a * n^c

fit_sizes = np.array(sizes)
fit_times = np.array(average_times)

coefficients = np.polyfit(np.log(fit_sizes), np.log(fit_times), 1)

c = coefficients[0]
a = np.exp(coefficients[1])

predicted_times = a * np.array(sizes)**c

print("Estimated power law exponent c:", c)


# Plot of the power law fit

plt.figure()
plt.loglog(sizes, average_times, 'o', label="Measured times")
plt.loglog(sizes, predicted_times, '-', label="Power law fit")
plt.xlabel("Maze size (n)")
plt.ylabel("Average execution time (seconds)")
plt.title("Power law scaling")
plt.legend()
plt.grid()
plt.show()


# Exponential fit: t = b * exp(k*n)

coefficients_exp = np.polyfit(fit_sizes, np.log(fit_times), 1)

k = coefficients_exp[0]
b = np.exp(coefficients_exp[1])

predicted_exp = b * np.exp(k * np.array(sizes))


# Compare the two models using R-squared

log_times = np.log(fit_times)

power_log_times = np.log(predicted_times)
exp_log_times = np.log(predicted_exp)

ss_total = np.sum((log_times - np.mean(log_times))**2)

r2_power = 1 - np.sum((log_times - power_log_times)**2) / ss_total
r2_exp = 1 - np.sum((log_times - exp_log_times)**2) / ss_total

print("R-squared power law:", r2_power)
print("R-squared exponential:", r2_exp)


# Estimating execution time for n = 1,000,000

large_n = 1000000

estimated_time = a * large_n**c

print()
print("Estimated execution time for n = 1,000,000:")
print(estimated_time, "seconds")
print("Estimated time in days:", estimated_time / (60 * 60 * 24))



maze, start = make_maze(n=101, seed=12345)
path = way_out(maze, start)
plot_maze(maze, start, path=path)
