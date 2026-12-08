import unittest

import genetic_algorithm as ga


class GeneticAlgorithmTest(unittest.TestCase):
    def test_objective_and_analytical_minimum(self):
        self.assertAlmostEqual(ga.objective(1.5), 1.75)
        self.assertAlmostEqual(ga.ANALYTICAL_MINIMUM, 1.5)

    def test_fitness_rewards_lower_objective_value(self):
        self.assertGreater(ga.fitness(1.5), ga.fitness(-10.0))

    def test_initial_population_respects_bounds(self):
        history, best_x, best_value = ga.run_ga(
            ga.GAParameters(population_size=40, generations=20),
            seed=7,
        )
        self.assertTrue(ga.LOWER_BOUND <= best_x <= ga.UPPER_BOUND)
        self.assertGreaterEqual(len(history), 1)
        self.assertAlmostEqual(best_value, ga.objective(best_x))

    def test_ga_finds_expected_minimum(self):
        _, best_x, best_value = ga.run_ga(
            ga.GAParameters(
                population_size=100,
                generations=120,
                crossover_probability=0.85,
                mutation_probability=0.05,
                elite_size=2,
            ),
            seed=42,
        )
        self.assertLess(abs(best_x - ga.ANALYTICAL_MINIMUM), 0.01)
        self.assertLess(abs(best_value - ga.ANALYTICAL_VALUE), 0.01)


if __name__ == "__main__":
    unittest.main()
