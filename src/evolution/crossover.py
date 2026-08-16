from src.llm.client import generate


def crossover_prompts(
    parent_a: str,
    parent_b: str
) -> str:

    crossover_instruction = f"""
You are part of a Genetic Algorithm for prompt optimization.

Combine the strengths of the following two prompts into a single improved prompt.

STRICT RULES:
- Keep the same task.
- Do NOT add new labels or classes.
- Preserve all placeholders such as {{text}}.
- Preserve output format instructions.
- Return ONLY the new prompt.
- Do not explain your answer.

PROMPT A:

{parent_a}

PROMPT B:

{parent_b}
"""

    result = generate(
        crossover_instruction
    )

    return result["response"].strip()