from core import Step, snapshot


def shell_sort(arr, tracer=None):
    arr = arr.copy()

    n = len(arr)
    gap = n // 2

    while gap > 0:

        for i in range(gap, n):

            temp = arr[i]
            j = i

            while j >= gap:

                if tracer:
                    tracer.add_comparison()

                yield Step(
                    "compare",
                    j - gap,
                    j,
                    snapshot(arr, tracer)
                )

                if arr[j - gap] <= temp:
                    break

                arr[j] = arr[j - gap]

                if tracer:
                    tracer.add_write()

                yield Step(
                    "write",
                    j - gap,
                    j,
                    snapshot(arr, tracer)
                )

                j -= gap

            arr[j] = temp

            if tracer:
                tracer.add_write()

            yield Step(
                "write",
                i,
                j,
                snapshot(arr, tracer)
            )

        gap //= 2

    yield Step(
        "done",
        -1,
        -1,
        snapshot(arr, tracer)
    )