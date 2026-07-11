"""
Модуль корзины: класс Cart.
"""

from product import Product

class Cart:
    """Корзина покупок."""
    def __init__(self):
        self.items = []  # список товаров (экземпляров Product)

    def add_product(self, product):
        """Добавляет товар в корзину."""
        self.items.append(product)

    def remove_product(self, index):
        """Удаляет товар из корзины по индексу."""
        if 0 <= index < len(self.items):
            self.items.pop(index)
            return True
        return False

    def clear(self):
        """Очищает корзину."""
        self.items = []

    def total_price(self, discount=0, tax=0):
        """
        Подсчёт общей стоимости с учётом скидки (в процентах) и налога (в процентах).
        """
        total = sum(p.price for p in self.items)
        if discount:
            total *= (1 - discount / 100)
        if tax:
            total *= (1 + tax / 100)
        return total

    def get_items(self):
        """Возвращает список товаров в корзине."""
        return self.items[:]

    def __str__(self):
        if not self.items:
            return "Корзина пуста."
        result = "Корзина:\n"
        for i, p in enumerate(self.items):
            result += f"{i+1}. {p}\n"
        result += f"\nОбщая стоимость (без скидок/налогов): {sum(p.price for p in self.items):.2f} руб."
        return result

    def sort_items(self, key, reverse=False, algorithm="quick"):
        """
        Сортирует товары в корзине по заданному ключу с использованием выбранного алгоритма.
        key: 'price', 'weight', 'category'
        reverse: False - по возрастанию, True - по убыванию
        algorithm: 'bubble', 'insertion', 'quick', 'merge'
        """
        if algorithm == "bubble":
            self._bubble_sort(key, reverse)
        elif algorithm == "insertion":
            self._insertion_sort(key, reverse)
        elif algorithm == "quick":
            self._quick_sort(0, len(self.items)-1, key, reverse)
        elif algorithm == "merge":
            self.items = self._merge_sort(self.items, key, reverse)
        else:
            raise ValueError("Неизвестный алгоритм сортировки")

    # Вспомогательные методы сортировки (реализованы внутри модуля для инкапсуляции)
    def _get_attr(self, obj, key):
        if key == "category":
            return obj.category.lower()
        elif key == "price":
            return obj.price
        elif key == "weight":
            return obj.weight
        else:
            raise ValueError("Недопустимый ключ сортировки")

    def _bubble_sort(self, key, reverse):
        n = len(self.items)
        for i in range(n):
            for j in range(0, n-i-1):
                a = self._get_attr(self.items[j], key)
                b = self._get_attr(self.items[j+1], key)
                if (a > b and not reverse) or (a < b and reverse):
                    self.items[j], self.items[j+1] = self.items[j+1], self.items[j]

    def _insertion_sort(self, key, reverse):
        for i in range(1, len(self.items)):
            current = self.items[i]
            j = i - 1
            while j >= 0:
                a = self._get_attr(self.items[j], key)
                b = self._get_attr(current, key)
                if (a > b and not reverse) or (a < b and reverse):
                    self.items[j+1] = self.items[j]
                    j -= 1
                else:
                    break
            self.items[j+1] = current

    def _quick_sort(self, low, high, key, reverse):
        if low < high:
            pi = self._partition(low, high, key, reverse)
            self._quick_sort(low, pi-1, key, reverse)
            self._quick_sort(pi+1, high, key, reverse)

    def _partition(self, low, high, key, reverse):
        pivot = self._get_attr(self.items[high], key)
        i = low - 1
        for j in range(low, high):
            curr = self._get_attr(self.items[j], key)
            if (curr <= pivot and not reverse) or (curr >= pivot and reverse):
                i += 1
                self.items[i], self.items[j] = self.items[j], self.items[i]
        self.items[i+1], self.items[high] = self.items[high], self.items[i+1]
        return i+1

    def _merge_sort(self, arr, key, reverse):
        if len(arr) <= 1:
            return arr
        mid = len(arr)//2
        left = self._merge_sort(arr[:mid], key, reverse)
        right = self._merge_sort(arr[mid:], key, reverse)
        return self._merge(left, right, key, reverse)

    def _merge(self, left, right, key, reverse):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            a = self._get_attr(left[i], key)
            b = self._get_attr(right[j], key)
            if (a <= b and not reverse) or (a >= b and reverse):
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result