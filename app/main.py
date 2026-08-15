from src.evaluator.run_evaluation import evaluate_prompt


def main():
    result = evaluate_prompt(
        "prompts/sentiment_v1.txt",
        num_samples=10
    )

    print("\nRESULTS")
    print(result)


if __name__ == "__main__":
    main()