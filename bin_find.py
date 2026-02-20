"""Напишите рекурсивную функцию для выполнения бинарного
поиска элемента в отсортированном списке. Функция должна
возвращать индекс найденного элемента или -1, если элемент не
найден"""
def bin_find(arr, elem):
    if len(arr) == 1:
        return 0 if arr[0] == elem else -1
    else:
        mid = len(arr)//2
        if arr[mid] == elem:
            return mid
        elif arr[mid] > elem:
            return bin_find(arr[:mid], elem)
        else:
            if bin_find(arr[mid:], elem) == -1:
                return -1
            else:
                return mid + bin_find(arr[mid:], elem)


arr_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]

print(bin_find(arr_list, 10))
print(bin_find(arr_list, 19))
print(bin_find(arr_list, 1))