from core import Step, snapshot


def insertion_sort(arr, tracer=None):
    arr = arr.copy()

    for i in range(1, len(arr)):

        key = arr[i]
        j = i - 1

        while j >= 0:

            if tracer:
                tracer.add_comparison()

            yield Step(
                "compare",
                j,
                i,
                snapshot(arr, tracer)
            )

            if arr[j] <= key:
                break

            arr[j + 1] = arr[j]

            if tracer:
                tracer.add_write()

            yield Step(
                "write",
                j,
                j + 1,
                snapshot(arr, tracer)
            )

            j -= 1

        arr[j + 1] = key

        if tracer:
            tracer.add_write()

        yield Step(
            "write",
            i,
            j + 1,
            snapshot(arr, tracer)
        )

    yield Step(
        "done",
        -1,
        -1,
        snapshot(arr, tracer)
    )