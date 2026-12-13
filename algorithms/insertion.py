from core import Step, Tracer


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
                arr.copy()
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
                arr.copy()
            )

            j -= 1

        arr[j + 1] = key

        if tracer:
            tracer.add_write()

        yield Step(
            "write",
            i,
            j + 1,
            arr.copy()
        )

    yield Step(
        "done",
        -1,
        -1,
        arr.copy()
    )