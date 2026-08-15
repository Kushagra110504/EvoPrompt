def calculate_fitness(
    accuracy: float,
    format_compliance: float,
    token_efficiency: float,
    latency_score: float
) -> float:
    fitness = (
        0.6 * accuracy +
        0.2 * format_compliance +
        0.1 * token_efficiency +
        0.1 * latency_score
    )

    return round(fitness, 4)