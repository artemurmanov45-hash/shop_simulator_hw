"""
Главный модуль: пользовательский интерфейс симулятора магазина.
"""

from product import Product, Catalog, create_sample_catalog
from cart import Cart

def print_menu():
    print("\n" + "="*50)
    print("   ДОБРО ПОЖАЛОВАТЬ В МАГАЗИН!")
    print("="*50)
    print("1. Просмотреть каталог товаров")
    print("2. Добавить товар в корзину (по номеру из каталога)")
    print("3. Удалить товар из корзины (по номеру в корзине)")
    print("4. Просмотреть корзину")
    print("5. Очистить корзину")
    print("6. Сортировать товары в корзине")
    print("7. Показать итоговую стоимость (со скидкой/налогом)")
    print("8. Выйти из программы")
    print("="*50)

def sort_options(cart):
    """Подменю для выбора алгоритма и параметров сортировки."""
    print("\n--- СОРТИРОВКА КОРЗИНЫ ---")
    key = input("Сортировать по (price/weight/category): ").strip().lower()
    if key not in ["price", "weight", "category"]:
        print("Некорректный ключ. Используйте price, weight или category.")
        return
    order = input("Порядок (asc/desc): ").strip().lower()
    reverse = (order == "desc")
    print("Выберите алгоритм сортировки:")
    print("1. Пузырьковая (Bubble Sort)")
    print("2. Вставками (Insertion Sort)")
    print("3. Быстрая (Quick Sort)")
    print("4. Слиянием (Merge Sort)")
    alg_choice = input("Введите номер (1-4): ").strip()
    alg_map = {"1": "bubble", "2": "insertion", "3": "quick", "4": "merge"}
    if alg_choice not in alg_map:
        print("Неверный выбор алгоритма.")
        return
    algorithm = alg_map[alg_choice]
    try:
        cart.sort_items(key, reverse, algorithm)
        print("Сортировка выполнена!")
    except Exception as e:
        print(f"Ошибка сортировки: {e}")

def main():
    catalog = create_sample_catalog()
    cart = Cart()

    while True:
        print_menu()
        choice = input("Выберите действие: ").strip()
        if choice == "1":
            print(catalog)
        elif choice == "2":
            print(catalog)
            try:
                idx = int(input("Введите номер товара для добавления: "))
                product = catalog.get_product(idx)
                if product:
                    cart.add_product(product)
                    print(f"Товар '{product.name}' добавлен в корзину.")
                else:
                    print("Товара с таким номером нет.")
            except ValueError:
                print("Введите целое число.")
        elif choice == "3":
            print(cart)
            try:
                idx = int(input("Введите номер товара в корзине для удаления: ")) - 1
                if cart.remove_product(idx):
                    print("Товар удалён.")
                else:
                    print("Некорректный номер.")
            except ValueError:
                print("Введите целое число.")
        elif choice == "4":
            print(cart)
        elif choice == "5":
            cart.clear()
            print("Корзина очищена.")
        elif choice == "6":
            if not cart.get_items():
                print("Корзина пуста, нечего сортировать.")
            else:
                sort_options(cart)
        elif choice == "7":
            if not cart.get_items():
                print("Корзина пуста.")
            else:
                try:
                    discount = float(input("Введите размер скидки (в %, 0 если нет): ") or 0)
                    tax = float(input("Введите размер налога (в %, 0 если нет): ") or 0)
                    total = cart.total_price(discount, tax)
                    print(f"Итоговая стоимость (с учётом скидки {discount}% и налога {tax}%): {total:.2f} руб.")
                except ValueError:
                    print("Введите числа.")
        elif choice == "8":
            print("Спасибо за покупки! До свидания.")
            break
        else:
            print("Неверный ввод. Попробуйте снова.")

if __name__ == "__main__":
    main()