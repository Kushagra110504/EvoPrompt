from pathlib import Path


def build_prompt(prompt_file: str, text: str) -> str:
    template = Path(prompt_file).read_text(encoding="utf-8")

    return template.replace("{text}", text)