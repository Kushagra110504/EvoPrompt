import pandas as pd


def load_dataset():
    """
    Load the Yelp sentiment dataset and return a pandas DataFrame.
    """

    file_path = "data/raw/sentiment_labelled_sentences/yelp_labelled.txt"

    df = pd.read_csv(
        file_path,
        sep="\t",
        header=None,
        names=["text", "label"]
    )

    return df