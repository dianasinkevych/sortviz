from core import Step

#--------WORKS ONLY WITH POSITIVE NUMBERS!!!-------------------------
def counting_sort(arr, tracer=None):
    arr = arr.copy()

    if len(arr) == 0:
        yield Step(
            "done",
            -1,
            -1,
            arr.copy()
        )
        return

    max_value = max(arr)

    count = [0] * (max_value + 1)

    # Підрахунок кількості входжень
    for value in arr:

        count[value] += 1

        if tracer:
            tracer.add_write()

        yield Step(
            "write",
            value,
            value,
            arr.copy()
        )

    # Формування відсортованого масиву
    index = 0

    for value in range(len(count)):

        while count[value] > 0:

            arr[index] = value

            if tracer:
                tracer.add_write()

            yield Step(
                "write",
                value,
                index,
                arr.copy()
            )

            count[value] -= 1
            index += 1

    yield Step(
        "done",
        -1,
        -1,
        arr.copy()
    )