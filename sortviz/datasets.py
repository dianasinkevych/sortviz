import random

def random_data(n, min_value=0, max_value=100):
    """
    Generate a random array.

    n: number of elements
    min_value: minimum possible value (default: 0)
    max_value: maximum possible value (default: 100)
    """
    return [
        random.randint(min_value, max_value)
        for _ in range(n)
    ]

def sorted_data(n):
    """
    Generate a sorted array.

    n: number of elements
    """
    return list(range(n))

def reversed_data(n):
    """
    Generate a reverse-sorted array.

    n: number of elements
    """

    return list(range(n, 0, -1))

def nearly_sorted_data(n, swaps=None):
    """
    Generate a nearly sorted array.

    n: number of elements
    swaps: number of random swaps to perform (default: 10% of n)
    """

    arr = list(range(n))

    if n < 2:
        return arr

    if swaps is None:
        swaps = max(1, n // 10)

    for _ in range(swaps):
        i = random.randint(0, n - 1)
        j = random.randint(0, n - 1)

        arr[i], arr[j] = arr[j], arr[i]

    return arr

def few_unique_data(n, unique_values=5):
    """
    Generate an array with few unique values.

    n: number of elements
    unique_values: number of distinct values (default: 5)
    """
    return [
        random.randint(0, unique_values - 1)
        for _ in range(n)
    ]

DATASETS = {
    "random": lambda n: random_data(n, 0, max(n, 1)),
    "sorted": sorted_data,
    "reversed": reversed_data,
    "nearly_sorted": nearly_sorted_data,
    "few_unique": few_unique_data,
}


def get_dataset(name, n, seed=None):
    """
    Generate a dataset by name.

    name: dataset type (random, sorted, reversed,
          nearly_sorted, few_unique)
    n: number of elements
    seed: random seed for reproducible experiments
    """
    if name not in DATASETS:
        raise ValueError(
            f"Unknown dataset '{name}'. Available: {', '.join(DATASETS)}"
        )

    if seed is not None:
        random.seed(seed)

    return DATASETS[name](n)