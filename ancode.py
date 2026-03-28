import sys

def main():
    print("Добро пожаловать в приложение-анкету!")
    print("Пожалуйста, ответьте на следующие вопросы.\n")
    
    # Вопрос 1: Вы летали в космос?
    while True:
        answer1 = input("1) Вы летали в космос? (да/нет): ").strip().lower()
        if answer1 in ['да', 'нет', 'yes', 'no']:
            # Приводим к стандартному виду "Да"/"Нет" для вывода
            if answer1 in ['да', 'yes']:
                answer1_display = "Да"
            else:
                answer1_display = "Нет"
            break
        else:
            print("Пожалуйста, введите 'да' или 'нет'.")
    
    # Вопрос 2: Вы пьёте воду?
    while True:
        answer2 = input("2) Вы пьёте воду? (да/нет): ").strip().lower()
        if answer2 in ['да', 'нет', 'yes', 'no']:
            if answer2 in ['да', 'yes']:
                answer2_display = "Да"
            else:
                answer2_display = "Нет"
            break
        else:
            print("Пожалуйста, введите 'да' или 'нет'.")
    
    # Вопрос 3: С какой ноги вы сегодня встали?
    while True:
        answer3 = input("3) С какой ноги вы сегодня встали? (левой/правой): ").strip().lower()
        if answer3 in ['левой', 'правой', 'левая', 'правая']:
            # Приводим к форме "с левой"/"с правой" для вывода
            if 'лев' in answer3:
                answer3_display = "с левой"
            else:
                answer3_display = "с правой"
            break
        else:
            print("Пожалуйста, введите 'левой' или 'правой'.")
    
    # Вопрос 4: На каком вы живёте этаже?
    while True:
        try:
            floor = input("4) На каком вы живёте этаже? (целое число): ").strip()
            answer4 = int(floor)
            # Проверяем, что этаж в разумных пределах (например, от -10 до 100)
            if answer4 < -10 or answer4 > 100:
                print("Пожалуйста, введите этаж в диапазоне от -10 до 100.")
                continue
            answer4_display = answer4
            break
        except ValueError:
            print("Ошибка: введите целое число.")
    
    # Вопрос 5: Сколько вам лет?
    while True:
        try:
            age = input("5) Сколько вам лет? (целое число): ").strip()
            answer5 = int(age)
            if answer5 < 0 or answer5 > 150:
                print("Пожалуйста, введите возраст от 0 до 150 лет.")
                continue
            answer5_display = answer5
            break
        except ValueError:
            print("Ошибка: введите целое число.")
    
    # Вывод заполненной анкеты
    print("\n" + "="*40)
    print("Результаты анкеты:")
    print("="*40)
    print(f"1) Вы летали в космос? {answer1_display}")
    print(f"2) Вы пьёте воду? {answer2_display}")
    print(f"3) С какой ноги вы сегодня встали? {answer3_display}")
    print(f"4) На каком вы живёте этаже? {answer4_display}")
    print(f"5) Сколько вам лет? {answer5_display}")
    print("="*40)
    
    # Небольшая логика для забавных комментариев
    if answer1_display == "Да":
        print("✨ Вау! Космический опыт — это впечатляет!")
    if answer2_display == "Нет":
        print("💧 Вам стоит пить воду — это полезно для здоровья.")
    if answer5_display < 18:
        print("🧒 Вы ещё молоды, впереди много открытий!")
    elif answer5_display > 60:
        print("👵👴 У вас богатый жизненный опыт!")

if __name__ == "__main__":
    main()