# Завдання 1
# Напишіть власний модуль string_utils.py з наступними
# функціями:
# ● Видалення знаків пунктуації з рядка: ,.?!;:
# ● Підрахунок кількості голосних у рядку
# ● Перевірка чи є рядок паліндромом(читається
# однаково задом наперед)
# Додатково у файлі string_utils.py напишіть код
# перевірки роботи функцій: користувач вводить назву
# функції та рядок, потрібно вивести результат.
# Ця перевірка не повинна запускатись при імпорті в
# іншому файлi


# def remove_punctuation(text):
#     for symbol in ",.?!;:":
#         text = text.replace(symbol, "")
#     return text
#
#
# def count_vowels(text):
#     vowels = "аеєиіїоуюя"
#     count = 0
#
#     for letter in text.lower():
#         if letter in vowels:
#             count += 1
#
#     return count
#
#
# def is_palindrome(text):
#     text = text.lower().replace(" ", "")
#
#     if text == text[::-1]:
#         return True
#     else:
#         return False
#
#
# if __name__ == "__main__":
#     name = input("Введіть назву функції: ")
#     text = input("Введіть рядок: ")
#
#     if name == "remove_punctuation":
#         print(remove_punctuation(text))
#
#     elif name == "count_vowels":
#         print(count_vowels(text))
#
#     elif name == "is_palindrome":
#         print(is_palindrome(text))
#
#     else:
#         print("Невідома функція")

# Завдання 2
# Використовуючи модуль з попереднього завдання, в
# новому файлі напишіть таку функцію
# Параметри: str – текст від користувача
# Функція повинна видалити всі знаки пунктуації,
# вивести на екран кількість голосних літер та чи є текст
# паліндромом

# import string_utils
#
#
# def check_text(text):
#     text = string_utils.remove_punctuation(text)
#
#     print("текст без знаків пунктуації:", text)
#     print("кількість голосних:", string_utils.count_vowels(text))
#     print("чи є паліндромом:", string_utils.is_palindrome(text))
#
#
# text = input("введіть текст: ")
# check_text(text)
