from core import Step, snapshot


def selection_sort(arr, tracer=None):
    arr = arr.copy()

    n = len(arr)

    for i in range(n):

        min_idx = i

        for j in range(i + 1, n):

            if tracer:
                tracer.add_comparison()

            yield Step(
                "compare",
                min_idx,
                j,
                snapshot(arr, tracer)
            )

            if arr[j] < arr[min_idx]:
                min_idx = j

        if min_idx != i:

            arr[i], arr[min_idx] = arr[min_idx], arr[i]

            if tracer:
                tracer.add_swap()

            yield Step(
                "swap",
                i,
                min_idx,
                snapshot(arr, tracer)
            )

    yield Step(
        "done",
        -1,
        -1,
        snapshot(arr, tracer)
    )