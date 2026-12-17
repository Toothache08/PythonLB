import sys
import math
import time
from cli import create_parser
from calc.equation import solve
from calc.stats import calculate_stats
from calc.series import calculate_series, FORMULAS
from calc.integrate import integrate
from calc.arrays import (
    validate_array,
    validate_fill,
    fill_array,
    validate_search,
    validate_order,
    binary_search,
    shuffle,
)
from calc.sorting import METHODS
from calc.selection import statistic
from calc.sorting import METHODS


def handle_solve(args):
    values = (args.a, args.b, args.c)

    if all(value is None for value in values):
        try:
            a = input("Введите A: ")
            b = input("Введите B: ")
            c = input("Введите C: ")
        except EOFError:
            raise ValueError("Не удалось прочитать коэффициенты")
    elif any(value is None for value in values):
        raise ValueError("Нужно указать все три коэффициента: -a, -b, -c")
    else:
        a, b, c = values

    try:
        a, b, c = int(a), int(b), int(c)
    except ValueError:
        raise ValueError("Коэффициент не является целым числом")

    kind, d, roots = solve(a, b, c)

    if kind == "линейное":
        print("Уравнение линейное")
        print(f"x = {roots[0]:.3f}")
        return 0

    print("Уравнение квадратное")
    print("Дискриминант:", d)

    if len(roots) == 2:
        print(f"x1 = {roots[0]:.3f}", f"x2 = {roots[1]:.3f}")
    elif len(roots) == 1:
        print(f"x = {roots[0]:.3f}")
    else:
        print("Действительных корней нет")

    return 0


def handle_stats(args):
    try:
        if args.input:
            with open(args.input, "r", encoding="utf-8-sig") as file:
                source = file
                numbers = []

                for line in source:
                    for word in line.split():
                        try:
                            value = float(word)
                        except ValueError:
                            raise ValueError(
                                f"{word} не является числом"
                            )

                        if not math.isfinite(value):
                            raise ValueError(
                                f"{word} не является конечным числом"
                            )

                        if abs(value) > 10000:
                            raise ValueError(
                                f"Значение {word} вне допустимого диапазона "
                                "[-10000; 10000]"
                            )

                        numbers.append(value)

                        if len(numbers) > 20:
                            raise ValueError(
                                "Количество чисел не должно превышать 20"
                            )
        else:
            numbers = []
            while True:
                a = input()
                if a=="":
                    break
                for w in a.split():
                    numbers.append(float(w))

            # for line in sys.stdin:
            #     for word in line.split():
            #         try:
            #             value = float(word)
            #         except ValueError:
            #             raise ValueError(
            #                 f"{word} не является числом"
            #             )

            #         if not math.isfinite(value):
            #             raise ValueError(
            #                 f"{word} не является конечным числом"
            #             )

            #         if abs(value) > 10000:
            #             raise ValueError(
            #                 f"Значение {word} вне допустимого диапазона "
            #                 "[-10000; 10000]"
            #             )

            #         numbers.append(value)

            #         if len(numbers) > 20:
            #             raise ValueError(
            #                 "Количество чисел не должно превышать 20"
            #             )

    except OSError as error:
        raise ValueError(
            f"Не удалось прочитать файл: {error}"
        ) from error

    if not numbers:
        raise ValueError("Числовой ряд пуст")

    result = calculate_stats(numbers)

    print("Количество:", result["count"])
    print(f'Сумма: {result["sum"]:.3f}')
    print(f'Ср. арифм.: {result["mean"]:.3f}')
    print(f'Сумма кв.: {result["sum_squares"]:.3f}')
    print(f'Ср. кв.: {result["rms"]:.3f}')
    print(f'Дисперсия: {result["variance"]:.3f}')
    print(f'СКО: {result["std_dev"]:.3f}')

    if result["sample_std_dev"] is None:
        print("Станд. откл.: не определено")
    else:
        print(f'Станд. откл.: {result["sample_std_dev"]:.3f}')

    print(f'Наименьшее: {result["min"]:.3f}')
    print(f'Наибольшее: {result["max"]:.3f}')
    print("Положительных:", result["positive_count"])
    print("Отрицательных:", result["negative_count"])

    return 0

def handle_series(args):
    term_function, formula = FORMULAS[args.func]

    total, count = calculate_series(
        term_function,
        terms=args.terms,
        eps=args.eps,
    )

    print("Функция:", args.func)
    print("Формула:", formula)
    print("Количество слагаемых:", count)
    print(f"Сумма: {total:.4f}")

    return 0

def handle_integrate(args):
    formula, result = integrate(
        args.func,
        args.start,
        args.end,
        args.steps,
    )

    print("Функция:", args.func)
    print("Формула:", formula)
    print(f"Интеграл: {result:.6f}")

    return 0


def read_array(path=None):

    if path is not None:
        try:
            with open(path, "r", encoding="utf-8-sig") as file:
                text = file.read()
        except (OSError, UnicodeError) as error:
            raise ValueError(
                f"Не удалось прочитать файл: {error}"
            ) from error

    else:
        print(
            "Введите целые числа. Для завершения "
            "введите пустую строку.",
            file=sys.stderr
        )

        lines = []

        while True:
            try:
                line = input()
            except EOFError:
                break

            if not line.strip():
                break

            lines.append(line)

        text = " ".join(lines)

    words = text.replace(",", " ").split()

    values = []

    for word in words:
        try:
            values.append(int(word))
        except ValueError:
            raise ValueError(
                f"Значение {word} не является целым числом"
            ) from None

    validate_array(values)

    return values


def write_array(values, path=None):
    text = " ".join(str(x) for x in values)

    if path is not None:
        try:
            with open(path, "w", encoding="utf-8") as file:
                file.write(text + "\n")
        except OSError as error:
            raise ValueError(
                f"Не удалось записать файл: {error}"
            ) from error

        print(
            f"Записано элементов: {len(values)} в файл {path}"
        )

    else:
        print(text)


def measure_time(name, operation, parameters):

    start = time.perf_counter()

    result = operation(*parameters)

    elapsed = time.perf_counter() - start

    print(
        f"Время операции {name}: {elapsed:.6f} с",
        file=sys.stderr
    )

    return result


def handle_fill(args):

    validate_fill(args.count, args.min, args.max)

    values = fill_array(
        args.count,
        args.min,
        args.max,
        args.seed,
    )

    write_array(values, args.output)

    return 0



def handle_sort(args):

    values = read_array(args.input)

    method = METHODS[args.method]

    descending = args.order == "desc"

    measure_time(
    f"sort ({args.method})",
    method,
    [values, descending]
    )

    write_array(values, args.output)

    print("Массив отсортирован.")

    return 0



def handle_search(args):

    validate_search(args.value)

    values = read_array(args.input)

    validate_order(values)

    index = binary_search(values, args.value)

    if index is None:
        print(
            f"Значение {args.value} не найдено.",
            file=sys.stderr
        )
        return 1

    print(
        f"Значение {args.value} имеет элемент "
        f"с индексом {index + 1}."
    )

    return 0

def handle_select(args):

    values = read_array(args.input)

    result = measure_time(
        "select",
        statistic,
        [values, args.rank, args.seed]
    )

    print(f"Значение порядковой статистики: {result}")

    return 0


def handle_shuffle(args):

    values = read_array(args.input)

    measure_time(
        "shuffle",
        shuffle,
        [values, args.seed]
    )

    write_array(values, args.output)

    print("Массив перемешан.")

    return 0


HANDLERS = {
    "solve": handle_solve,
    "stats": handle_stats,
    "series": handle_series,
    "integrate": handle_integrate,
    "fill": handle_fill,
    "sort": handle_sort,
    "search": handle_search,
    "select": handle_select,
    "shuffle": handle_shuffle,
}

def main():
    parser = create_parser()
    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        return 0

    try:
        return HANDLERS[args.command](args)

    except ValueError as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
