from calc.sorting import (
    bubble_sort,
    selection_sort,
    insertion_sort,
    counting_sort,
    quick,
    merge,
    heap
)

from calc.arrays import fill_array
import time


a = fill_array(2000, -100, 100)


def ti(m):
    b = a.copy()

    t = time.perf_counter()

    m(b)

    t = time.perf_counter() - t

    print(f"{m.__name__:20} {t:.6f} с")


ti(bubble_sort)
ti(selection_sort)
ti(insertion_sort)
ti(counting_sort)
ti(quick)
ti(merge)
ti(heap)
