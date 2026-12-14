from core import Step, snapshot

def merge_sort(arr, tracer=None):
    arr = arr.copy()

    yield from _merge_sort(arr, 0, len(arr) - 1, tracer)

    yield Step(
        "done",
        -1,
        -1,
        snapshot(arr, tracer)
    )


def _merge_sort(arr, left, right, tracer):

    if left >= right:
        return

    mid = (left + right) // 2

    yield from _merge_sort(arr, left, mid, tracer)
    yield from _merge_sort(arr, mid + 1, right, tracer)

    yield from _merge(arr, left, mid, right, tracer)


def _merge(arr, left, mid, right, tracer):

    left_part = arr[left:mid + 1]
    right_part = arr[mid + 1:right + 1]

    i = 0
    j = 0
    k = left

    while i < len(left_part) and j < len(right_part):

        if tracer:
            tracer.add_comparison()

        yield Step(
            "compare",
            left + i,
            mid + 1 + j,
            snapshot(arr, tracer)
        )

        if left_part[i] <= right_part[j]:

            arr[k] = left_part[i]

            if tracer:
                tracer.add_write()

            yield Step(
                "write",
                left + i,
                k,
                snapshot(arr, tracer)
            )

            i += 1

        else:

            arr[k] = right_part[j]

            if tracer:
                tracer.add_write()

            yield Step(
                "write",
                mid + 1 + j,
                k,
                snapshot(arr, tracer)
            )

            j += 1

        k += 1

    while i < len(left_part):

        arr[k] = left_part[i]

        if tracer:
            tracer.add_write()

        yield Step(
            "write",
            left + i,
            k,
            snapshot(arr, tracer)
        )

        i += 1
        k += 1

    while j < len(right_part):

        arr[k] = right_part[j]

        if tracer:
            tracer.add_write()

        yield Step(
            "write",
            mid + 1 + j,
            k,
            snapshot(arr, tracer)
        )

        j += 1
        k += 1