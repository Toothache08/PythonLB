
from calc.arrays import MIN_VALUE, MAX_VALUE


METHODS = {}


def out_of_order(a, b, descending=False):

    if descending:
        return a < b

    return a > b


def comes_before(a, b, descending=False):

    return out_of_order(b, a, descending)


def bubble_sort(values, descending=False):

    n = len(values)

    for i in range(n - 1):
        swapped = False

        for j in range(n - 1 - i):
            if out_of_order(
                values[j], values[j + 1], descending
            ):
                values[j], values[j + 1] = (
                    values[j + 1], values[j]
                )

                swapped = True

        if not swapped:
            break

METHODS["bubble"] = bubble_sort


def selection_sort(values, descending=False):

    n = len(values)

    for i in range(n - 1):
        best = i

        for j in range(i + 1, n):
            if out_of_order(
                values[best], values[j], descending
            ):
                best = j

        values[i], values[best] = (
            values[best], values[i]
        )


METHODS["selection"] = selection_sort


def insertion_sort(values, descending=False):

    n = len(values)

    for i in range(1, n):
        current = values[i]
        j = i

        while j > 0 and out_of_order(
            values[j - 1], current, descending
        ):
            values[j] = values[j - 1]
            j -= 1

        values[j] = current


METHODS["insertion"] = insertion_sort


def counting_sort(values, descending=False):

    counts = [0] * (MAX_VALUE - MIN_VALUE + 1)

    for value in values:
        counts[value - MIN_VALUE] += 1

    k = 0

    if descending:
        indices = range(len(counts) - 1, -1, -1)
    else:
        indices = range(len(counts))
    for i in indices:
        for j in range(counts[i]):
            values[k] = i + MIN_VALUE
            k += 1


METHODS["counting"] = counting_sort
