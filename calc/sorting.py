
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


def quick(values, descending=False):

    quick_sort(values, 0, len(values) - 1, descending)


def quick_sort(values, left, right, descending):

    while left < right:

        pivot = values[(left + right) // 2]

        i = left
        j = right

        while i <= j:

            while comes_before(values[i], pivot, descending):
                i += 1

            while comes_before(pivot, values[j], descending):
                j -= 1

            if i <= j:
                values[i], values[j] = values[j], values[i]

                i += 1
                j -= 1

        if j - left < right - i:
            quick_sort(values, left, j, descending)
            left = i
        else:
            quick_sort(values, i, right, descending)
            right = j


METHODS["quick"] = quick


def merge(values, descending=False):

    merge_sort(values, 0, len(values) - 1, descending)


def merge_sort(values, left, right, descending):

    if left >= right:
        return

    middle = (left + right) // 2

    merge_sort(values, left, middle, descending)

    merge_sort(values, middle + 1, right, descending)

    merge_parts(values, left, middle, right, descending)


def merge_parts(values, left, middle, right, descending):

    result = []

    i = left
    j = middle + 1

    while i <= middle and j <= right:

        if comes_before(values[j], values[i], descending):
            result.append(values[j])
            j += 1
        else:
            result.append(values[i])
            i += 1

    while i <= middle:
        result.append(values[i])
        i += 1

    while j <= right:
        result.append(values[j])
        j += 1

    values[left:right + 1] = result


METHODS["merge"] = merge


def sift_down(values, i, size, descending):

    while True:
        selected = i

        left = 2 * i + 1
        right = 2 * i + 2

        if left < size:
            if comes_before(
                values[selected], values[left], descending
            ):
                selected = left

        if right < size:
            if comes_before(
                values[selected], values[right], descending
            ):
                selected = right

        if selected == i:
            return

        values[i], values[selected] = (
            values[selected], values[i]
        )

        i = selected


def heap(values, descending=False):

    n = len(values)

    for i in range(n // 2 - 1, -1, -1):
        sift_down(values, i, n, descending)

    for end in range(n - 1, 0, -1):

        values[0], values[end] = values[end], values[0]

        sift_down(values, 0, end, descending)


METHODS["heap"] = heap
