from src.data.loader import load_dataset


def main():
    df = load_dataset()

    print("Dataset loaded successfully")
    print(f"Total Rows: {len(df)}")

    print("\nFirst Sample:")
    print(f"Text : {df.iloc[0]['text']}")
    print(f"Label: {df.iloc[0]['label']}")


if __name__ == "__main__":
    main()