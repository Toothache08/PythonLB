import random

MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000


def validate_array(values):

    if not 1 <= len(values) <= MAX_COUNT:
        raise ValueError(
            f"Количество элементов вне диапазона 1..{MAX_COUNT}"
        )

    for value in values:
        if not isinstance(value, int):
            raise ValueError(
                f"Значение {value} не является целым числом"
            )

        if not MIN_VALUE <= value <= MAX_VALUE:
            raise ValueError(
                f"Значение {value} вне диапазона "
                f"{MIN_VALUE}..{MAX_VALUE}"
            )


def validate_fill(count, low, high):

    if not 1 <= count <= MAX_COUNT:
        raise ValueError(
            f"количество элементов вне диапазона 1..{MAX_COUNT}"
        )

    if not MIN_VALUE <= low <= MAX_VALUE:
        raise ValueError(
            f"минимальное значение вне диапазона "
            f"{MIN_VALUE}..{MAX_VALUE}"
        )

    if not MIN_VALUE <= high <= MAX_VALUE:
        raise ValueError(
            f"максимальное значение вне диапазона "
            f"{MIN_VALUE}..{MAX_VALUE}"
        )

    if low > high:
        raise ValueError(
            "минимальное значение больше максимального"
        )


def fill_array(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):

    random.seed(seed)

    values = []

    for i in range(count):
        values.append(random.randint(low, high))

    return values


def validate_search(value):

    if abs(value) > MAX_SEARCH:
        raise ValueError(
            f"искомое значение вне диапазона "
            f"{-MAX_SEARCH}..{MAX_SEARCH}"
        )


def validate_order(values):

    for i in range(len(values) - 1):
        if values[i] > values[i + 1]:
            raise ValueError(
                "массив не упорядочен по возрастанию"
            )


def binary_search(values, target):

    left = 0
    right = len(values) - 1

    while left <= right:
        middle = (left + right) // 2

        if values[middle] == target:
            return middle

        if values[middle] < target:
            left = middle + 1

        else:
            right = middle - 1

    return None


def shuffle(values, seed=None):

    rng = random.Random(seed)

    for i in range(len(values) - 1, 0, -1):

        j = rng.randint(0, i)

        values[i], values[j] = values[j], values[i]
