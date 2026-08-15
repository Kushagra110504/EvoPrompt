def rank_population(results: list) -> list:
    return sorted(
        results,
        key=lambda x: x["fitness"],
        reverse=True
    )


def select_survivors(
    ranked_population: list,
    top_k: int = 2
) -> list:
    return ranked_population[:top_k]