"""Простые алгоритмы сортировки: пузырьком, выбором, вставками."""


def bubble_sort(arr):
    """Сортировка пузырьком. Соседние элементы сравниваются попарно,
    наибольший за проход 'всплывает' в конец списка. Сложность O(n^2)."""
    result = arr[:]  # не изменяем входной список
    n = len(result)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:  # список уже отсортирован — досрочный выход
            break
    return result


def selection_sort(arr):
    """Сортировка выбором. На каждом шаге ищем минимум в неотсортированной
    части и ставим его на текущую позицию. Сложность O(n^2)."""
    result = arr[:]
    n = len(result)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if result[j] < result[min_idx]:
                min_idx = j
        if min_idx != i:
            result[i], result[min_idx] = result[min_idx], result[i]
    return result


def insertion_sort(arr):
    """Сортировка вставками. Каждый элемент вставляется на своё место
    среди уже отсортированных. Сложность O(n^2), но быстра на почти
    отсортированных данных."""
    result = arr[:]
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


if __name__ == "__main__":
    # Проверка на трёх примерах, включая граничные случаи
    tests = [
        [5, 2, 9, 1, 5, 6],
        [],
        [1],
        [3, 3, 3],
        [9, 8, 7, 6, 5, 4, 3, 2, 1],
    ]
    for t in tests:
        expected = sorted(t)
        assert bubble_sort(t) == expected
        assert selection_sort(t) == expected
        assert insertion_sort(t) == expected
    print("Все тесты пройдены")
