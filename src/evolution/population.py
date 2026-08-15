from pathlib import Path


def load_population(prompts_dir: str) -> list:
    prompts = []

    for file in Path(prompts_dir).glob("*.txt"):
        prompts.append(str(file))

    return sorted(prompts)