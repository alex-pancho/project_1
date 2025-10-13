from random import randint

rock = 0
paper = 1
scisors = 2

##### Гра камінь ножиці папір

def game_rock_paper_scisors(user_input: int):
    pc_choose = randint(0, 2)

    if user_input == pc_choose:
        # It is a DRAW
        return None
    elif user_input == 1 and pc_choose == 0:
        # Paper beats Rock, user wins
        return True
    elif user_input == 2 and pc_choose == 1:
        # Scissors beats Paper, user wins
        return True
    elif user_input == 0 and pc_choose == 2:
        # Rock  beats Scissors, user wins
        return True
    else:
        # User loses
        return False


def game_result(game_output):
    if game_output is None:
        return "It is a DRAW"
    elif game_output:
        return "User wins"
    else:
        return "User loses"


def game_ask_user():
    user_input_str = ""

    while not isinstance(user_input_str, int):
        user_input_str = input("Choose to play 0 - Rock, 1 - Paper, 2 - Scissors: ")

        try:
            user_input_str = int(user_input_str)
            if not 0 <= user_input_str <= 2:
                user_input_str = ""
                print("Try agian but in range 0 to 2 inclusive")

        except:
            print("Try agian")

    game_output = game_rock_paper_scisors(int(user_input_str))
    print(game_result(game_output))

def start_game_rock_paper_scisors():
    while True:
        game_ask_user()
        user_input = game_menu()
        match user_input:
            case 1:
                continue
            case 2:
                break

#####################################################################

########  Гра вгадай слово

def print_main_task(rez_list, category, tip_list, tip_count):
    print(f"\nВгадайте слово в категорії {category}\r\n\t {" ".join(rez_list)}")

    if tip_count:
        print("Підказка:", end=' ')
        for i in range(0, tip_count):
            print(tip_list[i], end=' ')
        print()


def search_char_in_word(word: str, char: str, found_list=None, start: int = 0):
    if found_list is None:
        found_list = []

    position = word.find(char.upper(), start)
    if position != -1:
        found_list.append(position)
        return search_char_in_word(word, char, found_list, position + 1)
    return found_list
   

def check_user_input(word, user_input):
    found_list = []
    if len(user_input) == 1:
        found_list = search_char_in_word(word, user_input)
        if len(found_list) == 0:
            print(f"Немає такої букви у слові")
            return []
        else:
            return found_list
    else:
        if word == user_input.upper():
            found_list.extend(list(range(0, len(word))))
            return found_list
        else:
            return []


def ask_user_character(hidden_word):
    index_search = []
    user_input = ""
    while len(user_input) == 0:
        user_input = input("Введіть вашу букву: ")

        if len(user_input) == 1:
            if ord(user_input.upper()) >= ord("А") and ord(user_input.upper()) <= ord("Я"):
                if user_input.upper() in hidden_word:
                    print("Ця буква вже вгадана. Спробуйте знову.")
                    user_input = ""
                else:
                    break
            else:
                print("Спробуй знову, тільки букви від 'А' до 'Я'")
                user_input = ""
        else:
            print("Спробуй знову, тільки одну букву від 'А' до 'Я'")
            user_input = ""

    return user_input


def ask_user_word(word):
    user_input = ""
    ukr_alphabet = "АБВГҐДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЬЮЯ"
    while len(user_input) == 0:
        user_input = input("Ведіть вашу версію слова: ")

        if len(user_input) == len(word):
            for i in user_input:
            #     ch1 = i.upper()
            #     kod1 = ord(i.upper())
            #     kod2 = ord("А")
            #     kod3 = ord("Я")
            #     if not (ord(i.upper()) >= ord("А") and ord(i.upper()) <= ord("Я")):
                if i.upper() not in ukr_alphabet:
                    print("Спробуй знову, тільки букви від 'А' до 'Я'")
                    user_input = ""
                    break
            if len(user_input):
                break
        else:
            print(f"Спробуй знову, тільки все слово ({len(word)} букв). Тільки букви від 'А' до 'Я'")
            user_input = ""
    return user_input


word_quiz_dict = {
    "Природа": {
        "Сонце": ["світить вдень", "гаряче", "у небі"],
        "Річка": ["вода", "берег", "тече"],
        "Дерево": ["листя", "росте", "стовбур"]
    },
    "Професії": {
        "Програміст": ["комп’ютер", "код", "програми"],
        "Будівельник": ["цемент", "каска", "будинок"],
        "Вчитель": ["школа", "учні", "уроки"]
    }           
}


def get_quiz_assignment():
    # Отримуємо список категорій (ключів словника)
    categories = list(word_quiz_dict.keys())
    category_index = randint(0, len(categories) - 1)
    category_name = categories[category_index]

    # Вибираємо випадкове слово в категорії
    words = list(word_quiz_dict[category_name].keys())
    word_index = randint(0, len(words) - 1)
    word = words[word_index]

    return category_name, word


def start_game_guess_word():
    while True:
        category_name, word =  get_quiz_assignment()
        
        tips_list = word_quiz_dict[category_name][word]

        # print(f"Категорія: {category_name}, слово: {word}")
        # print("Підказки:", tips_list) 

        tip_count = 0
        word = word.upper()
        hidden_word = ["*"] * len(word)

        while "*" in hidden_word:
            print_main_task(hidden_word, category_name, tips_list, tip_count)
            if hidden_word.count("*") < len(hidden_word):
                user_input = input("\nВи готові назвати слово (1-Так/2-Ні): ")
                if user_input.upper() == "1":
                    user_input = ask_user_word(word)
                else:
                    user_input = ask_user_character(hidden_word)
            else:
                user_input = ask_user_character(hidden_word)

            found_list = check_user_input(word, user_input)
            if len(found_list) == 0:
                print("Нажаль Ви помилились")
                if tip_count < len(tips_list):
                    user_input = input("\nХочете взяти підказку (1-Так/2-Ні): ")
                    if user_input.upper() == "1":
                        tip_count +=1
                else:
                    print("Ви використали усі підказки")
                    user_input = input("\nВи використали усі підказки. Здаєтеся(1-Так/2-Ні): ")
                    if user_input.upper() == "1":
                        break
            else:
                for i in found_list:
                    hidden_word[i] = word[i]
                if len(found_list) < len(word):
                    print(f"\nВітаю: Ви вгадали букву ")
                else:
                    break

        if "*" in hidden_word:
            print(f"\nНажаль у Вас не вийшло. Загадане слово: Ви вгадали слово {word}")
        else:
            print(f"\nВітаю: Ви вгадали слово ")
    
        user_input = game_menu()
        match user_input:
            case 1:
                continue
            case 2:
                break

################################################################################


def game_menu():
    str_menu = """
        1. Граємо ще раз
        2. Вихід у головне меню
        """
    while True:
        user_input = input(str_menu)
        if(len(user_input) == 1 and user_input.isdigit()):
            if 1 <= int(user_input) <=2:
                return int(user_input)
        print(f"Помилка вводу. Спробуй знову тільки цифри [1-2]")
        continue 


def main_menu():
    str_menu = """
        1. Камінь-ножиці-папір
        2. Вгадай слово
        3. Вгадай число
        4. Хто хоче стати мільйонером
        5. Вихід
        """
    while True:
        user_input = input(str_menu)
        if(len(user_input) == 1 and user_input.isdigit()):
            if 1 <= int(user_input) <=5:
                return int(user_input)
        print(f"Помилка вводу. Спробуй знову тільки цифри [1-4]")
        continue


if __name__ == "__main__":
    print("Привіт! Давай пограємо.")
    while True:
        user_choose = main_menu()
        match(user_choose):
            case 1:
                start_game_rock_paper_scisors()
            case 2:
                start_game_guess_word()
            case 3|4:
                print("Гра в розробці. виберіть іншу")
            case 5:
                print("До побачення.")
                break



