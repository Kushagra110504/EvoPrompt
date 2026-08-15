from src.data.loader import load_dataset
from src.llm.client import generate
from src.prompts.template import build_prompt
from src.evaluator.evaluator import evaluate_prediction


def evaluate_prompt(prompt_file: str, num_samples: int = 10):
    df = load_dataset()

    correct_count = 0

    for _, row in df.head(num_samples).iterrows():
        text = row["text"]
        label = row["label"]

        prompt = build_prompt(prompt_file, text)

        result = generate(prompt)

        evaluation = evaluate_prediction(
            result["response"],
            label
        )

        if evaluation["correct"]:
            correct_count += 1

    accuracy = correct_count / num_samples

    return {
        "accuracy": accuracy,
        "samples": num_samples
    }