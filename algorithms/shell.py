from core import Step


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
                    arr.copy()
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
                    arr.copy()
                )

                j -= gap

            arr[j] = temp

            if tracer:
                tracer.add_write()

            yield Step(
                "write",
                i,
                j,
                arr.copy()
            )

        gap //= 2

    yield Step(
        "done",
        -1,
        -1,
        arr.copy()
    )