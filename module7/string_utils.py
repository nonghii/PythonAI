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
