"""
    Гру робити як окремий модуль guess_number.py для підключення в чат-бот
Гра пропонує обрати діапазон чисел (наприклад: 1–10, 1–50, 1–100).
Генерується випадкове число в обраному діапазоні.
Гравець вводить свої варіанти.
Бот відповідає:
🔼 "Моє число більше"
🔽 "Моє число менше"
✅ "Вітаю! Ти вгадав!"
Кількість спроб обмежена:
спроби = (довжина_діапазону // 2) - 1
"""

import random

range_start = None
range_end = None
secret_number = None
attempts = None
game_over = True



def choose_range_menu():
    """
    Вибір діапазону
    """
    print("🔢 Обери діапазон чисел:")
    print("1. 1–10")
    print("2. 1–50")
    print("3. 1–100")

    choice = input("Введи номер (1, 2 або 3): ")

    if choice == "1":
        return 1, 10
    elif choice == "2":
        return 1, 50
    elif choice == "3":
        return 1, 100
    else:
        print("❌ Невірний вибір, за замовчуванням: 1–100")
        return 1, 100

def start_game(start, end):
    """
        Генерація випадкового числа
    """
    global range_start, range_end, secret_number, attempts, game_over

    range_start = start
    range_end = end
    secret_number = random.randint(start, end)
    attempts = (end - start + 1) // 2 - 1
    game_over = False

    return f"Я загадав число вiд {start} до {end}. \nУ тебе {attempts} спроб!"

def make_guess(number: int):
    """
    Обробка введених відповідей
    """
    global attempts, game_over

    if game_over:
        return "Гра завершана."
    
    if number == secret_number:
        game_over = True
        return "✅ Ти виграв!"
    
    attempts -= 1

    if attempts <= 0:
        game_over = True
        return f"Cпроби закінчились, правильне число {secret_number}"
    
    if number < secret_number:
        return "🔼 Моє число більше"
    else:
        return "🔽 Моє число менше"
    

"""
перевiрка
"""

if __name__ == "__main__":
    start, end = choose_range_menu()
    print(start_game(start, end))

    while not game_over:
        guess = int(input("Введи число: "))
        print(make_guess(guess))

