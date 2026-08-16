from pathlib import Path

from src.evaluator.run_evaluation import evaluate_prompt

from src.evolution.population import load_population
from src.evolution.selection import (
    rank_population,
    select_survivors
)
from src.evolution.mutation import mutate_prompt
from src.evolution.crossover import crossover_prompts
from src.evolution.save_prompt import save_prompt
from src.evolution.replacement import choose_best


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

    print("\n=== SURVIVORS ===\n")

    for survivor in survivors:
        print(
            f"{survivor['prompt']} "
            f"(fitness={survivor['fitness']})"
        )

    # =========================
    # CROSSOVER
    # =========================

    parent_a_file = survivors[0]["prompt"]
    parent_b_file = survivors[1]["prompt"]

    parent_a_prompt = Path(
        parent_a_file
    ).read_text(
        encoding="utf-8"
    )

    parent_b_prompt = Path(
        parent_b_file
    ).read_text(
        encoding="utf-8"
    )

    crossover_child = crossover_prompts(
        parent_a_prompt,
        parent_b_prompt
    )

    save_prompt(
        crossover_child,
        "generated_prompts/crossover_child.txt"
    )

    crossover_evaluation = evaluate_prompt(
        "generated_prompts/crossover_child.txt",
        num_samples=10
    )

    print("\n=== CROSSOVER CHILD FITNESS ===\n")
    print(crossover_evaluation)

    print("\n=== CROSSOVER CHILD ===\n")
    print(crossover_child)

    # =========================
    # MUTATION
    # =========================

    parent_file = survivors[0]["prompt"]

    parent_prompt = Path(
        parent_file
    ).read_text(
        encoding="utf-8"
    )

    child_prompt = mutate_prompt(
        parent_prompt
    )

    save_prompt(
        child_prompt,
        "generated_prompts/child_1.txt"
    )

    child_evaluation = evaluate_prompt(
        "generated_prompts/child_1.txt",
        num_samples=10
    )

    winner = choose_best(
        survivors[0]["fitness"],
        child_evaluation["fitness"]
    )

    print("\n=== MUTATION CHILD FITNESS ===\n")
    print(child_evaluation)

    print("\n=== WINNER ===\n")
    print(winner)

    print("\n=== MUTATION CHILD PROMPT ===\n")
    print(child_prompt)


if __name__ == "__main__":
    main()