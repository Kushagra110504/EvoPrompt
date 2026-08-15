from src.evolution.population import load_population
from src.evaluator.run_evaluation import evaluate_prompt
from src.evolution.selection import (
    rank_population,
    select_survivors
)


def main():
    population = load_population("prompts")

    results = []

    for prompt_file in population:
        evaluation = evaluate_prompt(
            prompt_file,
            num_samples=10
        )

        results.append({
            "prompt": prompt_file,
            **evaluation
        })

    ranked = rank_population(results)

    survivors = select_survivors(
        ranked,
        top_k=2
    )

    print("\n=== PROMPT RANKING ===\n")

    for i, result in enumerate(ranked, start=1):
        print(f"{i}. {result['prompt']}")
        print(f"   Fitness: {result['fitness']}")
        print(f"   Accuracy: {result['accuracy']}")
        print(f"   Format Compliance: {result['format_compliance']}")
        print(f"   Average Latency: {result['average_latency']}")
        print()

    print("=== BEST PROMPT ===")
    print(ranked[0]["prompt"])

    print("\n=== SURVIVORS ===\n")

    for survivor in survivors:
        print(
            f"{survivor['prompt']} "
            f"(fitness={survivor['fitness']})"
        )


if __name__ == "__main__":
    main()