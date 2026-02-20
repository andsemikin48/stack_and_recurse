"""Сумма элементов списка"""

arr_list = []
for i in range(10, 100, 10):
    arr_list.append(i)

def sum_list(arr):
    if len(arr) == 1:
        return arr[0]
    else:
        return arr.pop() + sum_list(arr) #Тут можно использовать срез, но это дополнительное использование памяти
result = sum_list(arr_list)
print(result)