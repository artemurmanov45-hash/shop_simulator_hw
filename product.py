"""
Модуль товаров: класс Product и каталог товаров.
"""

class Product:
    """Класс товара с характеристиками."""
    def __init__(self, name, category, price, weight, description=""):
        self.name = name
        self.category = category
        self.price = price
        self.weight = weight
        self.description = description

    def __str__(self):
        return f"{self.name} | {self.category} | {self.price:.2f} руб. | {self.weight} кг | {self.description}"


class Catalog:
    """Управление каталогом товаров."""
    def __init__(self):
        self.products = []

    def add_product(self, product):
        """Добавляет товар в каталог."""
        self.products.append(product)

    def edit_product(self, index, **kwargs):
        """Редактирует товар по индексу (изменяет переданные атрибуты)."""
        if 0 <= index < len(self.products):
            for key, value in kwargs.items():
                if hasattr(self.products[index], key):
                    setattr(self.products[index], key, value)
            return True
        return False

    def remove_product(self, index):
        """Удаляет товар по индексу."""
        if 0 <= index < len(self.products):
            self.products.pop(index)
            return True
        return False

    def get_product(self, index):
        """Возвращает товар по индексу."""
        if 0 <= index < len(self.products):
            return self.products[index]
        return None

    def get_all(self):
        """Возвращает список всех товаров."""
        return self.products[:]

    def __str__(self):
        result = "Каталог товаров:\n"
        for i, p in enumerate(self.products):
            result += f"{i}. {p}\n"
        return result


def create_sample_catalog():
    """Создаёт пример каталога для демонстрации."""
    catalog = Catalog()
    products_data = [
        ("Ноутбук", "Электроника", 55000, 2.5, "Игровой ноутбук"),
        ("Смартфон", "Электроника", 30000, 0.2, "Флагманский смартфон"),
        ("Наушники", "Аудио", 5000, 0.1, "Беспроводные наушники"),
        ("Книга", "Книги", 800, 0.5, "Учебник по Python"),
        ("Футболка", "Одежда", 1200, 0.3, "Хлопковая футболка"),
        ("Джинсы", "Одежда", 3000, 0.7, "Классические джинсы"),
        ("Кроссовки", "Обувь", 4500, 1.0, "Беговые кроссовки"),
        ("Кофеварка", "Бытовая техника", 8000, 4.0, "Капельная кофеварка"),
        ("Микроволновка", "Бытовая техника", 12000, 12.0, "Микроволновая печь"),
        ("Пылесос", "Бытовая техника", 15000, 6.0, "Робот-пылесос")
    ]
    for name, cat, price, weight, desc in products_data:
        catalog.add_product(Product(name, cat, price, weight, desc))
    return catalog