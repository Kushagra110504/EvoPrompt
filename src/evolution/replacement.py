def choose_best(
    parent_fitness: float,
    child_fitness: float
) -> str:

    if child_fitness > parent_fitness:
        return "child"

    return "parent"