"""Algoritmo genetico para minimizar f(x) = x^2 - 3x + 4."""

from __future__ import annotations

import argparse
import csv
import json
import random
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Callable, Iterable

import matplotlib.pyplot as plt


LOWER_BOUND = -10.0
UPPER_BOUND = 20.0
ANALYTICAL_MINIMUM = 1.5
ANALYTICAL_VALUE = 1.75


@dataclass(frozen=True)
class GAParameters:
    population_size: int = 80
    generations: int = 150
    crossover_probability: float = 0.85
    mutation_probability: float = 0.05
    mutation_sigma: float = 1.0
    tournament_size: int = 3
    elite_size: int = 2
    stagnation_limit: int = 40


@dataclass(frozen=True)
class GenerationRecord:
    generation: int
    best_x: float
    best_value: float
    mean_value: float
    mean_fitness: float


def objective(x: float) -> float:
    return x * x - 3.0 * x + 4.0


def fitness(x: float) -> float:
    """Quanto menor o objetivo, maior a aptidao."""
    return -objective(x)


def clamp(value: float) -> float:
    return min(UPPER_BOUND, max(LOWER_BOUND, value))


def tournament_selection(
    population: Iterable[float],
    tournament_size: int,
    rng: random.Random,
) -> float:
    competitors = rng.sample(list(population), tournament_size)
    return max(competitors, key=fitness)


def arithmetic_crossover(
    parent_a: float,
    parent_b: float,
    rng: random.Random,
    alpha: float = 0.5,
) -> tuple[float, float]:
    weight = rng.uniform(-alpha, 1.0 + alpha)
    child_a = clamp(weight * parent_a + (1.0 - weight) * parent_b)
    weight = rng.uniform(-alpha, 1.0 + alpha)
    child_b = clamp(weight * parent_a + (1.0 - weight) * parent_b)
    return child_a, child_b


def gaussian_mutation(
    value: float,
    mutation_probability: float,
    sigma: float,
    rng: random.Random,
) -> float:
    if rng.random() < mutation_probability:
        return clamp(rng.gauss(value, sigma))
    return value


def run_ga(
    parameters: GAParameters,
    seed: int,
) -> tuple[list[GenerationRecord], float, float]:
    rng = random.Random(seed)
    population = [
        rng.uniform(LOWER_BOUND, UPPER_BOUND)
        for _ in range(parameters.population_size)
    ]
    history: list[GenerationRecord] = []
    generations_without_improvement = 0
    previous_best_value = float("inf")

    for generation in range(parameters.generations):
        values = [objective(x) for x in population]
        fitnesses = [fitness(x) for x in population]
        best_index = min(range(len(population)), key=lambda i: values[i])
        best_x = population[best_index]
        best_value = values[best_index]

        history.append(
            GenerationRecord(
                generation=generation,
                best_x=best_x,
                best_value=best_value,
                mean_value=sum(values) / len(values),
                mean_fitness=sum(fitnesses) / len(fitnesses),
            )
        )

        if best_value < previous_best_value - 1e-12:
            generations_without_improvement = 0
            previous_best_value = best_value
        else:
            generations_without_improvement += 1
        if generations_without_improvement >= parameters.stagnation_limit:
            break

        ranked = sorted(population, key=objective)
        new_population = ranked[:parameters.elite_size]

        while len(new_population) < parameters.population_size:
            parent_a = tournament_selection(
                population, parameters.tournament_size, rng
            )
            parent_b = tournament_selection(
                population, parameters.tournament_size, rng
            )

            if rng.random() < parameters.crossover_probability:
                child_a, child_b = arithmetic_crossover(
                    parent_a, parent_b, rng
                )
            else:
                child_a, child_b = parent_a, parent_b

            new_population.append(
                gaussian_mutation(
                    child_a,
                    parameters.mutation_probability,
                    parameters.mutation_sigma,
                    rng,
                )
            )
            if len(new_population) < parameters.population_size:
                new_population.append(
                    gaussian_mutation(
                        child_b,
                        parameters.mutation_probability,
                        parameters.mutation_sigma,
                        rng,
                    )
                )

        population = new_population

    final_values = [objective(x) for x in population]
    final_index = min(range(len(population)), key=lambda i: final_values[i])
    return history, population[final_index], final_values[final_index]


def run_sensitivity(
    runs: int = 20,
    generations: int = 150,
) -> dict[str, object]:
    scenarios = {
        "Mutacao baixa (1%)": GAParameters(
            mutation_probability=0.01,
            generations=generations,
        ),
        "Configuracao base (5%)": GAParameters(
            mutation_probability=0.05,
            generations=generations,
        ),
        "Mutacao alta (20%)": GAParameters(
            mutation_probability=0.20,
            generations=generations,
        ),
    }

    results: dict[str, object] = {}
    for name, parameters in scenarios.items():
        executions = []
        for seed in range(runs):
            history, best_x, best_value = run_ga(parameters, seed)
            executions.append(
                {
                    "seed": seed,
                    "best_x": best_x,
                    "best_value": best_value,
                    "absolute_error": abs(best_x - ANALYTICAL_MINIMUM),
                    "generations_run": len(history),
                }
            )
        mean_error = sum(item["absolute_error"] for item in executions) / runs
        mean_value = sum(item["best_value"] for item in executions) / runs
        mean_generations = sum(
            item["generations_run"] for item in executions
        ) / runs
        success_count = sum(
            item["absolute_error"] <= 0.01 for item in executions
        )
        results[name] = {
            "parameters": asdict(parameters),
            "executions": executions,
            "mean_absolute_error": mean_error,
            "mean_best_value": mean_value,
            "mean_generations_run": mean_generations,
            "success_count": success_count,
        }
    return results


def plot_sensitivity(
    sensitivity: dict[str, object],
    output_path: Path,
    seed: int = 42,
) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    for name, result in sensitivity.items():
        parameters = GAParameters(**result["parameters"])
        history, _, _ = run_ga(parameters, seed)
        axes[0].plot(
            [record.generation for record in history],
            [record.best_value for record in history],
            label=name,
        )
        axes[1].plot(
            [record.generation for record in history],
            [record.mean_value for record in history],
            label=name,
        )

    axes[0].axhline(
        ANALYTICAL_VALUE,
        color="black",
        linestyle="--",
        linewidth=1,
        label="Mínimo analítico",
    )
    axes[0].set_title("Melhor valor por geração")
    axes[0].set_xlabel("Geração")
    axes[0].set_ylabel("f(x)")
    axes[0].legend(fontsize=8)
    axes[0].grid(True, alpha=0.3)

    axes[1].axhline(
        ANALYTICAL_VALUE,
        color="black",
        linestyle="--",
        linewidth=1,
        label="Mínimo analítico",
    )
    axes[1].set_title("Valor médio da população")
    axes[1].set_xlabel("Geração")
    axes[1].set_ylabel("Média de f(x)")
    axes[1].legend(fontsize=8)
    axes[1].grid(True, alpha=0.3)

    fig.tight_layout()
    fig.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(fig)


def plot_representative_run(
    history: list[GenerationRecord],
    output_path: Path,
) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    generations = [record.generation for record in history]
    best_values = [record.best_value for record in history]
    mean_values = [record.mean_value for record in history]
    best_fitnesses = [-value for value in best_values]
    mean_fitnesses = [record.mean_fitness for record in history]

    axes[0].plot(generations, best_fitnesses, label="Melhor aptidão")
    axes[0].plot(generations, mean_fitnesses, label="Aptidão média")
    axes[0].set_title("Evolução da aptidão")
    axes[0].set_xlabel("Geração")
    axes[0].set_ylabel("Aptidão (-f(x))")
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)

    axes[1].plot(generations, best_values, label="Melhor f(x)")
    axes[1].plot(generations, mean_values, label="Média de f(x)")
    axes[1].axhline(
        ANALYTICAL_VALUE,
        color="black",
        linestyle="--",
        label="Mínimo analítico",
    )
    axes[1].set_title("Convergência da função objetivo")
    axes[1].set_xlabel("Geração")
    axes[1].set_ylabel("f(x)")
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)

    fig.tight_layout()
    fig.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(fig)


def write_sensitivity_csv(
    sensitivity: dict[str, object],
    output_path: Path,
) -> None:
    fieldnames = [
        "cenario",
        "seed",
        "melhor_x",
        "melhor_valor",
        "erro_absoluto",
        "geracoes",
    ]
    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for name, result in sensitivity.items():
            for execution in result["executions"]:
                writer.writerow(
                    {
                        "cenario": name,
                        "seed": execution["seed"],
                        "melhor_x": f'{execution["best_x"]:.12f}',
                        "melhor_valor": f'{execution["best_value"]:.12f}',
                        "erro_absoluto": f'{execution["absolute_error"]:.12f}',
                        "geracoes": execution["generations_run"],
                    }
                )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Executa o AG para minimizar x^2 - 3x + 4"
    )
    parser.add_argument("--runs", type=int, default=20)
    parser.add_argument("--generations", type=int, default=150)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent,
    )
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    parameters = GAParameters(generations=args.generations)
    history, best_x, best_value = run_ga(parameters, args.seed)

    representative_path = args.output_dir / "evolucao_representativa.png"
    plot_representative_run(history, representative_path)

    sensitivity = run_sensitivity(args.runs, args.generations)
    sensitivity_path = args.output_dir / "analise_sensibilidade.png"
    plot_sensitivity(sensitivity, sensitivity_path, args.seed)
    write_sensitivity_csv(
        sensitivity,
        args.output_dir / "resultados_sensibilidade.csv",
    )

    summary = {
        "representative": {
            "seed": args.seed,
            "parameters": asdict(parameters),
            "best_x": best_x,
            "best_value": best_value,
            "error": abs(best_x - ANALYTICAL_MINIMUM),
            "generations_run": len(history),
        },
        "sensitivity": sensitivity,
    }
    (args.output_dir / "resultados.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    print(json.dumps(summary["representative"], indent=2, ensure_ascii=False))
    for name, result in sensitivity.items():
        print(
            f"{name}: erro medio={result['mean_absolute_error']:.8f}; "
            f"sucessos={result['success_count']}/{args.runs}"
        )


if __name__ == "__main__":
    main()
