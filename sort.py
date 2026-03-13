def sorted():
    # Исходный список
    numbers = [64, 34, 25, 12, 22, 11, 90]

    # Сортировка по возрастанию
    sorted_numbers = sorted(numbers)
    print("Исходный список:", numbers)
    print("Отсортированный список:", sorted_numbers)

    # Сортировка по убыванию
    sorted_desc = sorted(numbers, reverse=True)
    print("По убыванию:", sorted_desc)

def bubble_sort(arr):
    n = len(arr)
    # Внешний цикл — количество проходов
    for i in range(n):
        # Флаг для оптимизации: если обменов не было, массив уже отсортирован
        swapped = False
        # Внутренний цикл — сравнение соседних элементов
        for j in range(0, n - i - 1):
            # Если текущий элемент больше следующего — меняем местами
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        # Если обменов не было — массив отсортирован, выходим
        if not swapped:
            break
    return arr

# Пример использования
numbers = [64, 34, 25, 12, 22, 11, 90]
print("До сортировки:", numbers)
sorted_numbers = bubble_sort(numbers.copy())  # Используем copy(), чтобы не менять исходный список
print("После пузырьковой сортировки:", sorted_numbers)
