from core import Step, snapshot


def heap_sort(arr, tracer=None):
    arr = arr.copy()
    n = len(arr)

    # Побудова купи
    for i in range(n // 2 - 1, -1, -1):
        yield from _heapify(arr, n, i, tracer)

    # Сортування
    for i in range(n - 1, 0, -1):

        arr[0], arr[i] = arr[i], arr[0]

        if tracer:
            tracer.add_swap()

        yield Step(
            "swap",
            0,
            i,
            snapshot(arr, tracer)
        )

        yield from _heapify(arr, i, 0, tracer)

    yield Step(
        "done",
        -1,
        -1,
        snapshot(arr, tracer)
    )


def _heapify(arr, heap_size, root, tracer=None):

    largest = root

    left = 2 * root + 1
    right = 2 * root + 2

    # Лівий нащадок
    if left < heap_size:

        if tracer:
            tracer.add_comparison()

        yield Step(
            "compare",
            left,
            largest,
            snapshot(arr, tracer)
        )

        if arr[left] > arr[largest]:
            largest = left

    # Правий нащадок
    if right < heap_size:

        if tracer:
            tracer.add_comparison()

        yield Step(
            "compare",
            right,
            largest,
            snapshot(arr, tracer)
        )

        if arr[right] > arr[largest]:
            largest = right

    # Якщо найбільший елемент не корінь
    if largest != root:

        arr[root], arr[largest] = arr[largest], arr[root]

        if tracer:
            tracer.add_swap()

        yield Step(
            "swap",
            root,
            largest,
            snapshot(arr, tracer)
        )

        yield from _heapify(
            arr,
            heap_size,
            largest,
            tracer
        )