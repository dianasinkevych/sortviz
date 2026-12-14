from core import Step, snapshot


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
        snapshot(arr, tracer)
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

def _order_pair(arr, a, b, tracer):
    if tracer:
        tracer.add_comparison()

    yield Step("compare", a, b, snapshot(arr, tracer))

    if arr[b] < arr[a]:
        arr[a], arr[b] = arr[b], arr[a]

        if tracer:
            tracer.add_swap()

        yield Step("swap", a, b, snapshot(arr, tracer))


def _median_of_three_to_high(arr, low, high, tracer):
    if high - low < 2:
        return

    mid = (low + high) // 2

    yield from _order_pair(arr, low, mid, tracer)
    yield from _order_pair(arr, low, high, tracer)
    yield from _order_pair(arr, mid, high, tracer)

    arr[mid], arr[high] = arr[high], arr[mid]

    if tracer:
        tracer.add_swap()

    yield Step("swap", mid, high, snapshot(arr, tracer))

def _partition(arr, low, high, tracer):

    yield from _median_of_three_to_high(arr, low, high, tracer)

    pivot = arr[high]

    i = low - 1

    for j in range(low, high):

        if tracer:
            tracer.add_comparison()

        yield Step(
            "compare",
            j,
            high,
            snapshot(arr, tracer)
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
                snapshot(arr, tracer)
            )

    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    if tracer:
        tracer.add_swap()

    yield Step(
        "swap",
        i + 1,
        high,
        snapshot(arr, tracer)
    )

    return i + 1