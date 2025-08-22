from random import choice

# обьявление глобальных переменных
with open("words_pool_true.txt") as f:
    data_words = f.read().split("\n")

russian_letters = "йцукенгшщзхъфывапролджэячсмитьбю"

ascii = [
    "______\nI    i\nI\nI\nI\nI\nI\nTTTTTTTTTTT",
    "______\nI    i\nI    O\nI\nI\nI\nI\nTTTTTTTTTTT",
    "______\nI    i\nI    O\nI    | \nI    |\nI\nI\nTTTTTTTTTTT",
    "______\nI    i\nI    O\nI   /|\nI    |\nI\nI\nTTTTTTTTTTT",
    f"______\nI    i\nI    O\nI   /|{'\\'}\nI    |\nI\nI\nTTTTTTTTTTT",
    f"______\nI    i\nI    O\nI   /|{'\\'}\nI    |\nI   /\nI\nTTTTTTTTTTT",
    f"______\nI    i\nI    O\nI   /|{'\\'}\nI    |\nI   / {'\\'}\nI\nTTTTTTTTTTT",
]
while True:
    print(f"{'=' * 40}\n1 - Новая игра\n2 - Выход")
    player_choice = input("Сделайте выбор >> ")
    if player_choice == "2":
        exit()
    elif player_choice != "1":
        print("Неправильный ввод, попробуйте еще раз")
        continue

    # Начало игры
    word = choice(data_words).lower()
    buf_word = list(word)
    count_of_errors = 0
    word_in_game = ["_"] * len(word)
    used_letters = set()
    flag_end_game = False
    step_result = ""
    while not flag_end_game:
        # Вывод игрового поля
        print(
            f"{'=' * 40}\n{ascii[count_of_errors]}\n{step_result}====={''.join(word_in_game)}====="
        )

        # Выбор буквы игроком
        player_letter_choice = input("Ваша следующая буква >> ").lower()

        # Логика выбора
        if len(player_letter_choice) != 1:
            print(f"{'=' * 40}\nОшибка! Введиет одну букву")
            step_result = ""
            continue
        elif player_letter_choice not in russian_letters:
            print(f"{'=' * 40}\nОшибка! Введите русскую букву")
            step_result = ""
            continue
        elif player_letter_choice in used_letters:
            print(f"{'=' * 40}\nОшибка! Вы уже вводили эту букву")
            step_result = ""
            continue
        used_letters.add(player_letter_choice)

        # Открытие буквы
        flag = False
        while player_letter_choice in buf_word:
            word_in_game[buf_word.index(player_letter_choice)] = player_letter_choice
            buf_word[buf_word.index(player_letter_choice)] = "_"
            flag = True
            step_result = "Вы отгодали букву! Так держать\n"

        # Подсчет ошибок
        if not flag:
            count_of_errors += 1
            step_result = "Ой, такой буквы в слове нету..\n"
        # Вывод результатов
        if count_of_errors == 6:
            print(
                f"{ascii[count_of_errors]}\nУпс, кажется вы проиграли\nЗагаданное слово было: {word}"
            )
            flag_end_game = True
        if "".join(buf_word) == "_" * len(buf_word):
            print(f"{'=' * 40}\nИ это победа! Вы лучший)\nОтгаданное слово: {word}")
            flag_end_game = True
