import itertools
import math
import time

import matplotlib.pyplot as plt

from common import plot_plan, to_names, tour_length


def exhaustive_search(n_cities):
    # Fix city 0 as the start to avoid counting the same cycle from every possible start.
    best_order = None
    best_length = float("inf")

    for rest in itertools.permutations(range(1, n_cities)):
        candidate = (0,) + rest
        length = tour_length(candidate)
        if length < best_length:
            best_length = length
            best_order = candidate

    return best_order, best_length


print(exhaustive_search(6))
print()

# Measure the time for 6 to 10 cities
times = []
for n_cities in range(6, 11):
    start_time = time.time()
    best_order, best_length = exhaustive_search(n_cities)
    elapsed = time.time() - start_time
    times.append(elapsed)

    print("cities:", n_cities)
    print("evaluated candidates:", math.factorial(n_cities - 1))
    print("best order:", to_names(best_order))
    print("best length:", round(best_length, 2))
    print("time:", round(elapsed, 3), "seconds")
    print()

    if n_cities == 6 or n_cities == 10:
        plot_plan(to_names(best_order), "exhaustive_" + str(n_cities) + ".png")

# Estimate for 24 cities: time per tour from the 10 city run, times 23! tours
time_per_tour = times[-1] / math.factorial(9)
estimate = time_per_tour * math.factorial(23)
print("estimated time for 24 cities:", estimate, "seconds")
print("in years:", estimate / (60 * 60 * 24 * 365))

plt.plot(range(6, 11), times, marker="o")
plt.xlabel("number of cities")
plt.ylabel("time (seconds)")
plt.title("Exhaustive search time")
plt.savefig("figures/exhaustive_time.png")
plt.close()
