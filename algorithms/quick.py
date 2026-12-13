from core import Step


def quick_sort(arr, tracer=None):
    arr = arr.copy()

    yield from _quick_sort(
        arr,
        0,
        len(arr) - 1,
        tracer
    )

    yield Step(
        "done",
        -1,
        -1,
        arr.copy()
    )


def _quick_sort(arr, low, high, tracer):

    if low < high:

        pivot_index = yield from _partition(
            arr,
            low,
            high,
            tracer
        )

        yield from _quick_sort(
            arr,
            low,
            pivot_index - 1,
            tracer
        )

        yield from _quick_sort(
            arr,
            pivot_index + 1,
            high,
            tracer
        )


def _partition(arr, low, high, tracer):

    pivot = arr[high]

    i = low - 1

    for j in range(low, high):

        if tracer:
            tracer.add_comparison()

        yield Step(
            "compare",
            j,
            high,
            arr.copy()
        )

        if arr[j] <= pivot:

            i += 1

            arr[i], arr[j] = arr[j], arr[i]

            if tracer:
                tracer.add_swap()

            yield Step(
                "swap",
                i,
                j,
                arr.copy()
            )

    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    if tracer:
        tracer.add_swap()

    yield Step(
        "swap",
        i + 1,
        high,
        arr.copy()
    )

    return i + 1