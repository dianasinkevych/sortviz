import random

import pytest

from sortviz.algorithms import ALGORITHMS
from sortviz.core import Tracer

ALL = list(ALGORITHMS.items())
ARRAYS = [
    [],
    [42],
    [2, 1],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [4, 1, 7, 2, 9, 5],
    [4, 2, 4, 1, 2, 1],
    [3, 3, 3, 3],
]
NEGATIVE = [-3, 5, -10, 0, 7, -3, 2]


def run(algorithm, arr, tracer=None):
    return list(algorithm(arr, tracer)) if tracer else list(algorithm(arr))


@pytest.mark.parametrize("name, algorithm", ALL)
@pytest.mark.parametrize("arr", ARRAYS)
def test_sorts_correctly(name, algorithm, arr):
    original = arr.copy()

    steps = run(algorithm, arr)

    assert steps[-1].kind == "done"
    assert steps[-1].array_state == sorted(arr)
    assert arr == original  # вхідний масив не змінено


@pytest.mark.parametrize("name, algorithm", ALL)
def test_random_large(name, algorithm):
    rng = random.Random(1)
    arr = [rng.randint(0, 500) for _ in range(300)]

    steps = run(algorithm, arr)

    assert steps[-1].array_state == sorted(arr)


@pytest.mark.parametrize("name, algorithm", ALL)
def test_negative_numbers(name, algorithm):
    steps = run(algorithm, NEGATIVE)

    assert steps[-1].array_state == sorted(NEGATIVE)


@pytest.mark.parametrize("name, algorithm", ALL)
@pytest.mark.parametrize("arr", ARRAYS + [NEGATIVE])
def test_event_contract(name, algorithm, arr):
    """Контракт для візуалізації: індекси завжди в межах масиву."""
    steps = run(algorithm, arr)
    n = len(arr)

    assert [s.kind for s in steps].count("done") == 1

    for step in steps:
        assert step.kind in {"compare", "swap", "write", "count", "done"}
        assert len(step.array_state) == n

        if step.kind == "done":
            assert (step.i, step.j) == (-1, -1)
        else:
            assert 0 <= step.i < n
            assert 0 <= step.j < n


@pytest.mark.parametrize("name, algorithm", ALL)
def test_tracer_counters(name, algorithm):
    tracer = Tracer()
    run(algorithm, [5, 3, 8, 1, 9, 2], tracer)

    assert tracer.comparisons >= 0
    assert tracer.swaps >= 0
    assert tracer.writes >= 0
    assert tracer.array_writes == tracer.writes + 2 * tracer.swaps


@pytest.mark.parametrize("name, algorithm", ALL)
def test_no_copy_mode_same_counters(name, algorithm):
    """Режим без копій дає ті самі лічильники й порожні array_state."""
    arr = [5, 3, 8, 1, 9, 2, 5, 0]

    with_states = Tracer(record_states=True)
    without_states = Tracer(record_states=False)

    steps_a = run(algorithm, arr, with_states)
    steps_b = run(algorithm, arr, without_states)

    assert with_states.summary()["comparisons"] == without_states.summary()["comparisons"]
    assert with_states.swaps == without_states.swaps
    assert with_states.writes == without_states.writes
    assert len(steps_a) == len(steps_b)
    assert all(s.array_state is None for s in steps_b if s.kind != "done")
    assert all(s.array_state is not None for s in steps_a)


@pytest.mark.parametrize("name", ["Quick"])
def test_quick_sort_deep_recursion_cases(name):
    """Відсортований і зворотний масиви не повинні давати RecursionError."""
    algorithm = ALGORITHMS[name]
    tracer = Tracer(record_states=False)

    for arr in (list(range(1500)), list(range(1500, 0, -1))):
        steps = run(algorithm, arr, tracer)
        assert steps[-1].kind == "done"


def test_counting_sort_events():
    steps = run(ALGORITHMS["Counting"], [3, 1, 2, 1])
    kinds = [s.kind for s in steps]

    assert kinds == ["count"] * 4 + ["write"] * 4 + ["done"]


def test_counting_sort_counts_only_output_writes():
    tracer = Tracer()
    run(ALGORITHMS["Counting"], [3, 1, 2, 1], tracer)

    assert tracer.writes == 4
    assert tracer.comparisons == 0
