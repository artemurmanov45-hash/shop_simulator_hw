"""
Модуль с независимыми реализациями алгоритмов сортировки для демонстрации.
"""

def bubble_sort(arr, key_func=None, reverse=False):
    arr_copy = arr[:]
    n = len(arr_copy)
    for i in range(n):
        for j in range(0, n-i-1):
            a = key_func(arr_copy[j]) if key_func else arr_copy[j]
            b = key_func(arr_copy[j+1]) if key_func else arr_copy[j+1]
            if (a > b and not reverse) or (a < b and reverse):
                arr_copy[j], arr_copy[j+1] = arr_copy[j+1], arr_copy[j]
    return arr_copy

def insertion_sort(arr, key_func=None, reverse=False):
    arr_copy = arr[:]
    for i in range(1, len(arr_copy)):
        current = arr_copy[i]
        j = i - 1
        while j >= 0:
            a = key_func(arr_copy[j]) if key_func else arr_copy[j]
            b = key_func(current) if key_func else current
            if (a > b and not reverse) or (a < b and reverse):
                arr_copy[j+1] = arr_copy[j]
                j -= 1
            else:
                break
        arr_copy[j+1] = current
    return arr_copy

def quick_sort(arr, key_func=None, reverse=False):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    left = []
    right = []
    for x in arr[:-1]:
        a = key_func(x) if key_func else x
        b = key_func(pivot) if key_func else pivot
        if (a <= b and not reverse) or (a >= b and reverse):
            left.append(x)
        else:
            right.append(x)
    return quick_sort(left, key_func, reverse) + [pivot] + quick_sort(right, key_func, reverse)

def merge_sort(arr, key_func=None, reverse=False):
    if len(arr) <= 1:
        return arr
    mid = len(arr)//2
    left = merge_sort(arr[:mid], key_func, reverse)
    right = merge_sort(arr[mid:], key_func, reverse)
    return merge(left, right, key_func, reverse)

def merge(left, right, key_func, reverse):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        a = key_func(left[i]) if key_func else left[i]
        b = key_func(right[j]) if key_func else right[j]
        if (a <= b and not reverse) or (a >= b and reverse):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result