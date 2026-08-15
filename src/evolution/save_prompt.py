from pathlib import Path


def save_prompt(
    prompt_text: str,
    output_file: str
):
    Path(output_file).write_text(
        prompt_text,
        encoding="utf-8"
    )