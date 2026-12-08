# Code used by all the files: reading the data, tour_length, report_runs and plot_plan
import csv
import os

import matplotlib.pyplot as plt
import numpy as np

os.makedirs("figures", exist_ok=True)

# Map of Europe
europe_map = plt.imread("map.png")

# Lists of city coordinates
city_coords = {
    "Barcelona": [2.154007, 41.390205], "Belgrade": [20.46, 44.79], "Berlin": [13.40, 52.52],
    "Brussels": [4.35, 50.85], "Bucharest": [26.10, 44.44], "Budapest": [19.04, 47.50],
    "Copenhagen": [12.57, 55.68], "Dublin": [-6.27, 53.35], "Hamburg": [9.99, 53.55],
    "Istanbul": [28.98, 41.02], "Kyiv": [30.52, 50.45], "London": [-0.12, 51.51],
    "Madrid": [-3.70, 40.42], "Milan": [9.19, 45.46], "Moscow": [37.62, 55.75],
    "Munich": [11.58, 48.14], "Paris": [2.35, 48.86], "Prague": [14.42, 50.07],
    "Rome": [12.50, 41.90], "Saint Petersburg": [30.31, 59.94], "Sofia": [23.32, 42.70],
    "Stockholm": [18.06, 60.33], "Vienna": [16.36, 48.21], "Warsaw": [21.02, 52.24]}

with open("european_cities.csv", "r") as f:
    data = list(csv.reader(f, delimiter=';'))
    cities = data[0]

# data[0] is the city names, the rest is the distances
distances = np.array(data[1:], dtype=float)


def tour_length(city_order):
    # Same as tour_length in Lecture 2, but I used the distance matrix
    # instead of computing the distance from coordinates.
    total_length = 0.0
    for i in range(len(city_order)):
        a = city_order[i]
        b = city_order[(i + 1) % len(city_order)]
        total_length += distances[a, b]
    return total_length


def report_runs(lengths):
    # Report best, worst, mean and standard deviation over a set of runs.
    print("best:", round(np.min(lengths), 2))
    print("worst:", round(np.max(lengths), 2))
    print("mean:", round(np.mean(lengths), 2))
    print("std:", round(np.std(lengths), 2))


def to_names(city_order):
    # plot_plan needs city names, not indices
    return [cities[i] for i in city_order]


# A method you can use to plot your plan on the map.
# Same as in the assignment, but the plot is saved to the figures folder.
def plot_plan(city_order, filename):
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.imshow(europe_map, extent=[-14.56, 38.43, 37.697 + 0.3, 64.344 + 2.0], aspect="auto")

    # Map (long, lat) to (x, y) for plotting
    for index in range(len(city_order) - 1):
        current_city_coords = city_coords[city_order[index]]
        next_city_coords = city_coords[city_order[index+1]]
        x, y = current_city_coords[0], current_city_coords[1]
        #Plotting a line to the next city
        next_x, next_y = next_city_coords[0], next_city_coords[1]
        plt.plot([x, next_x], [y, next_y])

        plt.plot(x, y, 'ok', markersize=5)
        plt.text(x, y, index, fontsize=12)
    #plotting from last to first city
    first_city_coords = city_coords[city_order[0]]
    first_x, first_y = first_city_coords[0], first_city_coords[1]
    plt.plot([next_x, first_x], [next_y, first_y])
    #Plotting a marker and index for the final city
    plt.plot(next_x, next_y, 'ok', markersize=5)
    plt.text(next_x, next_y, index+1, fontsize=12)
    plt.savefig("figures/" + filename)
    plt.close()
