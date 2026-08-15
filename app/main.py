from src.data.loader import load_dataset
from src.llm.client import generate


def main():
    df = load_dataset()

    first_text = df.iloc[0]["text"]

    result = generate(first_text)

    print("Dataset loaded successfully")
    print(f"Total Rows: {len(df)}")

    print("\nInput Text:")
    print(first_text)

    print("\nModel Response:")
    print(result["response"])

    print("\nLatency:")
    print(f"{result['latency']:.3f} seconds")


if __name__ == "__main__":
    main()