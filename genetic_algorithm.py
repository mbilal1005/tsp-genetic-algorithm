import time

import matplotlib.pyplot as plt
import numpy as np

from common import plot_plan, report_runs, to_names, tour_length


def evaluate_population(population):
    # Fitness is the tour length. Shorter is better, so we minimize.
    return np.array([tour_length(individual) for individual in population])


def parent_selection(population, fitness, rng, tournament_size):
    # Tournament selection, like tournament_select in the Lecture 5 notebook.
    # We use argmin instead of argmax because a shorter tour is better in this instance.
    contenders = rng.choice(len(population), size=tournament_size, replace=False)
    winner = contenders[np.argmin(fitness[contenders])]
    return population[winner].copy()


def pmx_child(parent_a, parent_b, cut1, cut2):
    # Partially mapped crossover (PMX) from the lecture
    child = np.full(len(parent_a), -1)

    # copy the segment from parent a
    child[cut1:cut2] = parent_a[cut1:cut2]

    # place the cities from the same segment in parent b that are not copied yet
    for i in range(cut1, cut2):
        city = parent_b[i]
        if city in child:
            continue
        position = i
        while cut1 <= position < cut2:
            position = np.where(parent_b == parent_a[position])[0][0]
        child[position] = city

    # the rest is copied from parent b
    for i in range(len(child)):
        if child[i] == -1:
            child[i] = parent_b[i]

    return child


def crossover(parent_a, parent_b, rng):
    # PMX keeps a lot of the adjacency information from the parents,
    # which is what matters in TSP 
    cut1, cut2 = sorted(rng.choice(len(parent_a) + 1, size=2, replace=False))
    child_a = pmx_child(parent_a, parent_b, cut1, cut2)
    child_b = pmx_child(parent_b, parent_a, cut1, cut2)
    return child_a, child_b


def mutation(individual, rng):
    # Inversion mutation: reverse the cities between two random positions.
    # Only two links in the tour are broken.
    mutated = individual.copy()
    i, j = sorted(rng.choice(len(individual), size=2, replace=False))
    mutated[i:j + 1] = mutated[i:j + 1][::-1]
    return mutated


def survivor_selection(population, fitness, offspring):
    # (mu + lambda) like in the survivor selection example from Lecture 5:
    # parents and offspring together, keep the best len(population).
    all_candidates = np.vstack([population, offspring])
    all_fitness = evaluate_population(all_candidates)
    best_indices = np.argsort(all_fitness)[:len(population)]
    next_population = all_candidates[best_indices]
    return next_population


def run_evolutionary_algorithm(n_cities, population_size, generations, seed):
    # Same structure as run_binary_ea in the Lecture 5 notebook
    rng = np.random.default_rng(seed)
    population = np.array([rng.permutation(n_cities) for _ in range(population_size)])
    history = {"best": [], "mean": []}

    for generation in range(generations + 1):
        fitness = evaluate_population(population)
        history["best"].append(fitness.min())
        history["mean"].append(fitness.mean())

        if generation == generations:
            break

        offspring = []
        while len(offspring) < population_size:
            parent_a = parent_selection(population, fitness, rng, tournament_size=3)
            parent_b = parent_selection(population, fitness, rng, tournament_size=3)
            child_a, child_b = crossover(parent_a, parent_b, rng)
            child_a = mutation(child_a, rng)
            child_b = mutation(child_b, rng)
            offspring.extend([child_a, child_b])

        population = survivor_selection(population, fitness, np.array(offspring[:population_size]))

    return population, {key: np.array(value) for key, value in history.items()}


def run_experiment(n_cities, generations, filename):
    # Run the GA 20 times for each population size and report the results
    for population_size in [10, 50, 100]:
        lengths = []
        best_histories = []
        best_tours = []

        start_time = time.time()
        for seed in range(20):
            population, history = run_evolutionary_algorithm(n_cities, population_size, generations, seed)
            fitness = evaluate_population(population)
            lengths.append(fitness.min())
            best_tours.append(population[np.argmin(fitness)])
            best_histories.append(history["best"])
        time_per_run = (time.time() - start_time) / 20

        print("GA,", n_cities, "cities, population size", population_size)
        report_runs(lengths)
        print("time per run:", round(time_per_run, 2), "seconds")
        print("tours evaluated per run:", population_size + generations * population_size)
        print()

        if n_cities == 24:
            best_run = np.argmin(lengths)
            plot_plan(to_names(best_tours[best_run]), "ga_24_pop" + str(population_size) + ".png")

        # average over the 20 runs of the best tour in each generation
        plt.figure(n_cities)
        plt.plot(np.mean(best_histories, axis=0), label="population " + str(population_size))

    plt.figure(n_cities)
    plt.xlabel("generation")
    plt.ylabel("average best tour length (20 runs)")
    plt.title("GA, " + str(n_cities) + " cities")
    plt.legend()
    plt.savefig("figures/" + filename)
    plt.close()


run_experiment(24, 500, "ga_24_curves.png")
run_experiment(10, 100, "ga_10_curves.png")
