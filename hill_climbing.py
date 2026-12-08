import numpy as np

from common import plot_plan, report_runs, to_names, tour_length

np.random.seed(57)


def get_neighbors(order):
    # A neighbor is the same tour with two cities swapped
    neighbors = []
    for i in range(len(order)):
        for j in range(i + 1, len(order)):
            neighbor = order.copy()
            neighbor[i], neighbor[j] = neighbor[j], neighbor[i]
            neighbors.append(neighbor)
    return neighbors


def hill_climb(start_order, n_cities, max_steps):
    # Same idea as hill_climb in Lecture 2: look at the neighbors,
    # move to the best one if it is better, otherwise stop.
    best_order = list(start_order)
    best_length = tour_length(best_order)

    for _ in range(max_steps):
        candidates = get_neighbors(best_order)
        best = min(candidates, key=tour_length)
        if tour_length(best) < best_length:
            best_order = best
            best_length = tour_length(best)
        else:
            break

    return best_order, best_length


max_steps = 1000

# Run the hill climbing algorithm 20 times and report, first for n=10 cities
n_runs = 20
n_cities = 10
lengths = []
orders = []

for _ in range(n_runs):
    start_order = list(np.random.permutation(n_cities))
    order, length = hill_climb(start_order, n_cities, max_steps)
    lengths.append(length)
    orders.append(order)

print("Hill climbing, 10 cities")
report_runs(lengths)
plot_plan(to_names(orders[0]), "hill_climbing_10.png")
print()

# report for all n=24 cities
n_cities = 24
lengths = []
orders = []

for _ in range(n_runs):
    start_order = list(np.random.permutation(n_cities))
    order, length = hill_climb(start_order, n_cities, max_steps)
    lengths.append(length)
    orders.append(order)

print("Hill climbing, 24 cities")
report_runs(lengths)
plot_plan(to_names(orders[0]), "hill_climbing_24.png")
