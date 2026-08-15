from src.data.loader import load_dataset
from src.llm.client import generate
from src.prompts.template import build_prompt
from src.evaluator.evaluator import evaluate_prediction


def main():
    df = load_dataset()

    text = df.iloc[0]["text"]
    label = df.iloc[0]["label"]

    prompt = build_prompt(
        "prompts/sentiment_v1.txt",
        text
    )

    result = generate(prompt)

    evaluation = evaluate_prediction(
        result["response"],
        label
    )

    print("\nINPUT:")
    print(text)

    print("\nGROUND TRUTH:")
    print(label)

    print("\nMODEL RESPONSE:")
    print(result["response"])

    print("\nEVALUATION:")
    print(evaluation)

    print("\nLATENCY:")
    print(f"{result['latency']:.3f} seconds")


if __name__ == "__main__":
    main()