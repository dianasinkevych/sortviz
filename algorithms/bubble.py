from core import Step, snapshot


def bubble_sort(arr, tracer=None):
    arr = arr.copy()

    n = len(arr)

    for i in range(n):
        for j in range(n - i - 1):

            if tracer:
                tracer.add_comparison()

            yield Step(
                "compare",
                j,
                j + 1,
                snapshot(arr, tracer)
            )

            if arr[j] > arr[j + 1]:

                arr[j], arr[j + 1] = arr[j + 1], arr[j]

                if tracer:
                    tracer.add_swap()

                yield Step(
                    "swap",
                    j,
                    j + 1,
                    snapshot(arr, tracer)
                )

    yield Step(
        "done",
        -1,
        -1,
        snapshot(arr, tracer)
    )