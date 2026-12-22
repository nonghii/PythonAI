# Завдання 1
# Напишіть функцію, яка відображає наступний текст
# “Don't compare yourself with anyone in this world…
# if you do so, you are insulting yourself.”
# Bill Gates

# def show_quote():
#     print("Don't compare yourself with anyone in this world…")
#     print("if you do so, you are insulting yourself.")
#     print("Bill Gates")
#
# show_quote()

# Завдання 2
# Напишіть функцію, яка відображає пустий(лише межі)
# або заповнений квадрат.
# Параметри:
# ● int – довжина сторони
# ● str – символ для заповнення
# ● bool - логічна змінна(назвіть її is_full) чи квадрат має
# бути заповненим

# def show_square(length: int, symbol: str, is_full: bool):
#
#     for i in range(length):
#         if is_full:
#             print(symbol * length)
#         else:
#             if i == 0 or i == length - 1:
#                 print(symbol * length)
#             else:
#                 print(symbol + " " * (length - 2) + symbol)
#
#
# show_square(5, "*", False)

# Завдання 3
# У кав’ярні подають такі напої
# ● Еспресо – 60 грн
# ● Американо – 75 грн
# ● Капучино – 90 грн
# ● Латте – 100 грн
# Напишіть функцію, яка повертає вартість замовлення
# Параметри:
# ● int – кількість чашок кави
# ● str – назва кави
# Результат: int, вартість замовлення
# Напишіть також функцію яка показує меню кав’ярні
# Використовуючи ці функції напишіть програму з таким
# функціоналом
# 1. показати меню
# 2. замовити каву
# 3. вихід


# def show_menu():
#     print("Еспресо - 60 грн")
#     print("Американо - 75 грн")
#     print("Капучино - 90 грн")
#     print("Латте - 100 грн")
#
# def calculate_order(count, coffee):
#     if coffee == "Еспресо":
#         return count * 60
#     elif coffee == "Американо":
#         return count * 75
#     elif coffee == "Капучино":
#         return count * 90
#     elif coffee == "Латте":
#         return count * 100
#
# while True:
#     print("1. Показати меню")
#     print("2. Замовити каву")
#     print("3. Вихід")
#     choice = input("Ваш вибір: ")
#
#     if choice == "1":
#         show_menu()
#
#     elif choice == "2":
#         coffee = input("Введіть назву кави: ")
#         count = int(input("Кількість чашок: "))
#         price = calculate_order(count, coffee)
#         print("Вартість:", price, "грн")
#
#     elif choice == "3":
#         break
