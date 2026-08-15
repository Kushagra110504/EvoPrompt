def evaluate_prediction(prediction: str, ground_truth: int) -> dict:
    prediction = prediction.strip().lower()

    if prediction == "positive":
        predicted_label = 1
        format_compliant = True

    elif prediction == "negative":
        predicted_label = 0
        format_compliant = True

    else:
        predicted_label = None
        format_compliant = False

    correct = predicted_label == ground_truth

    return {
        "prediction": predicted_label,
        "ground_truth": ground_truth,
        "correct": correct,
        "format_compliant": format_compliant
    }