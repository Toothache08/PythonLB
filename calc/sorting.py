
from calc.arrays import MIN_VALUE, MAX_VALUE


METHODS = {}


def out_of_order(a, b, descending=False):

    if descending:
        return a < b

    return a > b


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
