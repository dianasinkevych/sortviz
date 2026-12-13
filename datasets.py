import random

def random_data(n, min_value=0, max_value=100):
    """
    Random array
    n: number of elements
    min_value: minimum value (default: 0)
    max_value: maximum value (default: 100)
    """
    return [
        random.randint(min_value, max_value)
        for _ in range(n)
    ]

def sorted_data(n):
    """
    Sorted array
    n: number of elements
    """
    return list(range(n))

def reversed_data(n):
    """
    Reversed sorted array
    n: number of elements
    """
    return list(range(n, 0, -1))

def nearly_sorted_data(n, swaps=None):
    """
    Nearly sorted array
    n: number of elements
    swaps: number of swaps (default: None)
    """

    arr = list(range(n))

    if swaps is None:
        swaps = max(1, n // 10)

    for _ in range(swaps):
        i = random.randint(0, n - 1)
        j = random.randint(0, n - 1)

        arr[i], arr[j] = arr[j], arr[i]

    return arr

def few_unique_data(n, unique_values=5):
    """
    Few unique values array
    n: number of elements
    unique_values: number of unique values (default: 5)
    """
    return [
        random.randint(0, unique_values - 1)
        for _ in range(n)
    ]