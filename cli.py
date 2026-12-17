import argparse
from calc.series import FORMULAS
from calc.arrays import MIN_VALUE, MAX_VALUE
from calc.sorting import METHODS


def create_parser():
    """Создаёт разборщик аргументов приложения mathtool."""

    parser = argparse.ArgumentParser(
        prog="mathtool",
        description=(
            "mathtool — консольная программа для математических вычислений.\n\n"
            "Программа поддерживает девять команд:\n"
            "  solve      — решение линейных и квадратных уравнений;\n"
            "  stats      — вычисление статистических показателей;\n"
            "  series     — вычисление суммы числового ряда;\n"
            "  integrate  — численное интегрирование функций;\n"
            "  fill       — генерация массива случайных чисел;\n"
            "  sort       — сортировка массива;\n"
            "  search     — двоичный поиск элемента;\n"
            "  select     — поиск порядковой статистики;\n"
            "  shuffle    — перемешивание массива.\n\n"
            "Для получения подробной информации о команде используйте:\n"
            "  python mathtool.py ИМЯ_КОМАНДЫ --help"
        ),
        epilog=(
            "Примеры:\n"
            "  python mathtool.py solve -a 1 -b -3 -c 2\n"
            "  python mathtool.py stats --input numbers.txt\n"
            "  python mathtool.py series --func sqplus --terms 100\n"
            "  python mathtool.py series --func third --eps 0.0001\n"
            "  python mathtool.py integrate --func root "
            "--from -5 --to 5 --steps 100\n"
            "  python mathtool.py select -k 4 -i selection.txt --seed 1\n"
            "  python mathtool.py shuffle -i selection.txt --seed 1 -o shuffled.txt\n\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False,
    )

    commands = parser.add_subparsers(dest="command")

    solve_parser = commands.add_parser(
        "solve",
        help="решение линейных и квадратных уравнений",
        description=(
            "Решает уравнение вида A*x^2 + B*x + C = 0.\n\n"
            "Если A равно нулю, программа решает линейное уравнение.\n"
            "Если A не равно нулю, вычисляется дискриминант:\n"
            "D = B^2 - 4*A*C.\n\n"
            "Коэффициенты должны быть целыми числами.\n"
            "Допустимый диапазон каждого коэффициента: от -10000 до 10000."
        ),
        epilog=(
            "Примеры:\n"
            "  python mathtool.py solve -a 1 -b -3 -c 2\n"
            "  python mathtool.py solve -a 1 -b 2 -c 1\n"
            "  python mathtool.py solve -a 0 -b 2 -c -6\n\n"
            "Если коэффициенты не указаны, программа запросит их отдельно."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False,
        
    )
    solve_parser.add_argument("-a", help="коэффициент A")
    solve_parser.add_argument("-b", help="коэффициент B")
    solve_parser.add_argument("-c", help="коэффициент C")
    stats_parser = commands.add_parser(
        "stats",
        help="показатели числовой последовательности",
        description=(
            "Вычисляет статистические характеристики набора чисел.\n\n"
            "Вычисляемые показатели:\n"
            "  количество чисел;\n"
            "  сумма и среднее арифметическое;\n"
            "  сумма квадратов и среднее квадратичное;\n"
            "  дисперсия;\n"
            "  среднее квадратичное отклонение;\n"
            "  выборочное стандартное отклонение;\n"
            "  минимальное и максимальное значения;\n"
            "  количество положительных и отрицательных чисел.\n\n"
            "Числа разделяются пробелами или переводами строк.\n"
            "Данные можно передать через файл или стандартный ввод."
        ),
        epilog=(
            "Примеры:\n"
            "  python mathtool.py stats --input numbers.txt\n"
            "  type numbers.txt | python mathtool.py stats\n\n"
            "Если в последовательности только одно число, "
            "выборочное стандартное отклонение не определено."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False,
    )
    stats_parser.add_argument(
        "--input",
        help="путь к файлу с числами"
    )

    series_parser = commands.add_parser(
        "series",
        help="сумма числового ряда",
        description=(
            "Вычисляет сумму одного из доступных числовых рядов.\n\n"
            "Поддерживаются два ряда:\n"
            "  sqplus — чередующийся ряд со знаменателем n^2 + 1;\n"
            "  third  — чередующийся ряд со знаменателем 3*n.\n\n"
            "Способ вычисления задаётся одним из параметров:\n"
            "  --terms — количество слагаемых;\n"
            "  --eps   — ограничение на величину очередного слагаемого.\n\n"
            "Эти параметры нельзя использовать одновременно."
        ),
        epilog=(
            "Примеры:\n"
            "  python mathtool.py series --func sqplus --terms 100\n"
            "  python mathtool.py series --func third --terms 50\n"
            "  python mathtool.py series --func sqplus --eps 0.0001\n"
            "  python mathtool.py series --func third --eps 0.0001\n\n"
            "Максимальное количество слагаемых при задании --terms: 10000.\n"
            "Максимальное количество итераций: 100000."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False,
    )
    series_parser.add_argument(
        "--func",
        choices=sorted(FORMULAS),
        required=True,
        help="название числового ряда"
    )

    series_group = series_parser.add_mutually_exclusive_group(
        required=True
    )

    series_group.add_argument(
        "--terms",
        type=int,
        help="количество слагаемых"
    )

    series_group.add_argument(
        "--eps",
        type=float,
        help="точность вычисления"
    )

    integrate_parser = commands.add_parser(
        "integrate",
        help="численное интегрирование",
        description=(
            "Вычисляет определённый интеграл численным методом "
            "средних прямоугольников.\n\n"
            "Доступные функции:\n"
            "  ratio — x / (x + 1), допустимый промежуток [0; 20];\n"
            "  root  — sqrt(x^2 + 1), допустимый промежуток [-5; 5].\n\n"
            "Параметры:\n"
            "  --from  — начало промежутка интегрирования;\n"
            "  --to    — конец промежутка интегрирования;\n"
            "  --steps — количество шагов разбиения."
        ),
        epilog=(
            "Примеры:\n"
            "  python mathtool.py integrate --func ratio "
            "--from 0 --to 20 --steps 1000\n"
            "  python mathtool.py integrate --func root "
            "--from -5 --to 5 --steps 1000\n\n"
            "Количество шагов должно быть от 1 до 100000.\n"
            "Конец промежутка должен быть больше начала."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False,
    )
    
    integrate_parser.add_argument(
        "--func",
        choices=["ratio", "root"],
        required=True,
        help="название интегрируемой функции"
    )

    integrate_parser.add_argument(
        "--from",
        dest="start",
        type=float,
        required=True,
        help="начало промежутка интегрирования"
    )

    integrate_parser.add_argument(
        "--to",
        dest="end",
        type=float,
        required=True,
        help="конец промежутка интегрирования"
    )

    integrate_parser.add_argument(
        "--steps",
        type=int,
        required=True,
        help="количество шагов интегрирования"
    )

    fill_parser = commands.add_parser(
        "fill",
        help="генерация массива случайных чисел",
        allow_abbrev=False,
    )

    fill_parser.add_argument(
        "-c", "--count",
        type=int,
        required=True,
        help="количество элементов"
    )

    fill_parser.add_argument(
        "--min",
        type=int,
        default=MIN_VALUE,
        help="минимальное значение элемента"
    )

    fill_parser.add_argument(
        "--max",
        type=int,
        default=MAX_VALUE,
        help="максимальное значение элемента"
    )

    fill_parser.add_argument(
        "--seed",
        type=int,
        help="начальное значение генератора"
    )

    fill_parser.add_argument(
        "-o", "--output",
        help="файл для сохранения массива"
    )

    sort_parser = commands.add_parser(
        "sort",
        help="сортировка массива целых чисел",
        allow_abbrev=False,
    )

    sort_parser.add_argument(
        "-m", "--method",
        choices=METHODS.keys(),
        required=True,
        help="метод сортировки"
    )

    sort_parser.add_argument(
        "--order",
        choices=["asc", "desc"],
        default="asc",
        help="направление сортировки"
    )

    sort_parser.add_argument(
        "-i", "--input",
        help="файл с исходным массивом"
    )

    sort_parser.add_argument(
        "-o", "--output",
        help="файл для сохранения результата"
    )

    # Двоичный поиск
    search_parser = commands.add_parser(
        "search",
        help="двоичный поиск элемента массива",
        allow_abbrev=False,
    )

    search_parser.add_argument(
        "-v", "--value",
        type=int,
        required=True,
        help="искомое целое число"
    )

    search_parser.add_argument(
        "-i", "--input",
        help="файл с отсортированным массивом"
    )


    select_parser = commands.add_parser(
        "select",
        help="поиск порядковой статистики",
        description=(
            "Находит k-ю порядковую статистику массива "
            "без полной сортировки.\n\n"
            "Номер статистики начинается с 1.\n"
            "Повторяющиеся элементы учитываются."
        ),
        epilog=(
            "Примеры:\n"
            "  python mathtool.py select -k 4 -i selection.txt --seed 1\n"
            "  python mathtool.py select -k 1\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False,
    )

    select_parser.add_argument(
        "-k", "--rank",
        type=int,
        required=True,
        help="номер порядковой статистики"
    )

    select_parser.add_argument(
        "-i", "--input",
        help="файл с исходным массивом"
    )

    select_parser.add_argument(
        "--seed",
        type=int,
        help="начальное значение генератора"
    )

    shuffle_parser = commands.add_parser(
        "shuffle",
        help="перемешивание массива",
        description=(
            "Перемешивает массив целых чисел "
            "по алгоритму Фишера — Йетса.\n\n"
            "Количество и значения элементов сохраняются.\n"
            "При одинаковом массиве и seed результат "
            "перемешивания воспроизводится."
        ),
        epilog=(
            "Примеры:\n"
            "  python mathtool.py shuffle -i selection.txt --seed 1\n"
            "  python mathtool.py shuffle -i selection.txt "
            "--seed 1 -o shuffled.txt\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False,
    )

    shuffle_parser.add_argument(
        "-i", "--input",
        help="файл с исходным массивом"
    )

    shuffle_parser.add_argument(
        "-o", "--output",
        help="файл для сохранения перемешанного массива"
    )

    shuffle_parser.add_argument(
        "--seed",
        type=int,
        help="начальное значение генератора"
    )

    return parser