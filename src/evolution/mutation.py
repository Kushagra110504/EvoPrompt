from src.llm.client import generate


def mutate_prompt(prompt_text: str) -> str:
    mutation_instruction = f"""
You are part of a Genetic Algorithm for prompt optimization.

Rewrite the following prompt to improve task accuracy while preserving its core intent.

STRICT RULES:
- Do NOT change the task.
- Do NOT add new labels or classes.
- Keep exactly the same output labels.
- Preserve all placeholders such as {{text}}.
- Preserve ALL output-format instructions.
- Do NOT remove requirements like "Return ONLY one word".
- Return ONLY the rewritten prompt.
- Do not explain your changes.

Prompt:

{prompt_text}
"""

    result = generate(mutation_instruction)

    return result["response"].strip()