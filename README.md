# Travelling salesman: exhaustive search, hill climbing and a genetic algorithm

Finding the shortest round trip through 24 European cities, solved three ways and compared.
Written in Python with NumPy for IN3050 (Introduction to Artificial Intelligence and Machine Learning) at the University of Oslo.

![Best tour found by the genetic algorithm for all 24 cities](figures/ga_24_pop100.png)

## Results

| Method | 10 cities | 24 cities |
|---|---|---|
| Exhaustive search | 7486.31 km, about 1 second | would take about 2 billion years |
| Hill climbing, 20 runs | best 7486.31, mean 7593.93 | best 12612.03, mean 13866.88 |
| Genetic algorithm, 20 runs, population 100 | 7486.31 in every run | best 12287.07, mean 12395.63 |

Exhaustive search has to check (n-1)! tours, so the time goes up about ten times for every city added. Ten cities is 362 880 tours. All 24 cities is 23!, around 2.6 * 10^22.

The hill climber swaps two cities at a time and stops when no swap helps. It sometimes finds the best tour for 10 cities, but it often gets stuck in a local optimum, and the spread for 24 cities is large.

The genetic algorithm found the optimal 10-city tour in all 20 runs with population 50 and 100, while checking only 5 000 to 10 000 tours. For 24 cities one run takes a few seconds.

![Average best tour length per generation](figures/ga_24_curves.png)

## The genetic algorithm

- **Representation:** a permutation of the cities
- **Parent selection:** tournament selection with size 3
- **Crossover:** partially mapped crossover (PMX), which keeps a lot of which cities are next to each other
- **Mutation:** inversion, which reverses a part of the tour and only breaks two links
- **Survivor selection:** (mu + lambda), so parents and children compete and the best tour is never lost
- **Population sizes:** 10, 50 and 100, with 500 generations for 24 cities

Population 100 gave the best average, with 50 close behind at half the running time. Population 10 was clearly worse and spread out more.

## Run it

```
pip install -r requirements.txt
python3 exhaustive_search.py
python3 hill_climbing.py
python3 genetic_algorithm.py
```

Run the scripts from this folder. Plots are saved to `figures/`.

## Files

- `common.py` reads the distance matrix and has `tour_length`, `report_runs` and `plot_plan`, which the other scripts share
- `exhaustive_search.py`, `hill_climbing.py`, `genetic_algorithm.py` are the three methods
- `european_cities.csv` has the distances between the cities, and `map.png` is the background map, both from the course
