from src.data.loader import load_dataset
from src.llm.client import generate
from src.prompts.template import build_prompt
from src.evaluator.evaluator import evaluate_prediction
from src.fitness.fitness import calculate_fitness


def evaluate_prompt(prompt_file: str, num_samples: int = 10):
    df = load_dataset()

    correct_count = 0
    compliant_count = 0
    total_latency = 0
    total_tokens = 0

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

        if evaluation["format_compliant"]:
            compliant_count += 1

        total_latency += result["latency"]
        total_tokens += result["total_tokens"]

    accuracy = correct_count / num_samples

    format_compliance = compliant_count / num_samples

    average_latency = total_latency / num_samples

    average_tokens = total_tokens / num_samples

    token_efficiency = max(
        0,
        min(
            1,
            1 - (average_tokens / 500)
        )
    )

    latency_score = max(
        0,
        min(
            1,
            1 - (average_latency / 5)
        )
    )

    fitness = calculate_fitness(
        accuracy=accuracy,
        format_compliance=format_compliance,
        token_efficiency=token_efficiency,
        latency_score=latency_score
    )

    return {
        "accuracy": round(accuracy, 4),
        "format_compliance": round(format_compliance, 4),
        "average_latency": round(average_latency, 4),
        "average_tokens": round(average_tokens, 2),
        "fitness": fitness,
        "samples": num_samples
    }