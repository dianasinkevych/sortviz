from core import Step, snapshot


def counting_sort(arr, tracer=None):
    arr = arr.copy()

    if len(arr) == 0:
        yield Step("done", -1, -1, snapshot(arr, tracer))
        return

    min_value = min(arr)
    max_value = max(arr)

    count = [0] * (max_value - min_value + 1)

    # Підрахунок кількості входжень
    for index, value in enumerate(arr):
        count[value - min_value] += 1
        yield Step("count", index, index, snapshot(arr, tracer))

    # Формування відсортованого масиву
    index = 0

    for offset in range(len(count)):
        value = offset + min_value

        while count[offset] > 0:
            arr[index] = value

            if tracer:
                tracer.add_write()

            yield Step("write", index, index, snapshot(arr, tracer))

            count[offset] -= 1
            index += 1

    yield Step("done", -1, -1, snapshot(arr, tracer))