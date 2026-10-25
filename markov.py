import random

def build_markov_chain(filename, n_gram=2): # Функция для построения цепи маркова (по умолчанию пары слов)
    try: # Проверка на существование файла
        with open(filename, 'r', encoding='utf-8') as file: # Чтение файла и добавление его в text (след. строка)
            text = file.read()
    except FileNotFoundError: # Если файл не был найден во время выполнения with open...
        print(f"Ошибка: Файл {filename} не найден.")
        return None

    # Разбиваем текст на слова с помощью .split()
    words = text.split()
    
    # Если текст слишком короткий для текущей длины цепочки
    if len(words) < n_gram:
        return None
    
    # Создем пустой словарь, здесь ключом будет слово (или кортеж слов для например n_gram=3), а значением будет список подходящих для продолжения слов 
    chain = {}
    
    # Цикл для прохождения по словам
    for i in range(len(words) - n_gram + 1): # Не выходим за пределы текста, например для памяти 2 слова и 5 текста из слов возможных пар (5-2+1)=4
        # Формируем ключ словаря
        key = tuple(words[i : i + n_gram - 1]) # Tuple превращает список в неизменяемый кортеж. Берем элементы с индекса i по индекс i + n_gram - 1 не включая его (для памяти 2 будет кортеж из 1 слов, для 3 кортеж из 2 и т.д.)
        # Берем слово, стоящее после ключа
        next_word = words[i + n_gram - 1]

        # Записываем данные в словарь, если ключ еще не в словаре, создаем его и даем ему пустой список
        if key not in chain:
            chain[key] = []
        chain[key].append(next_word) # .append(next_word) добавляет next_word в конец списка значений для ключа (т.е. после этого ключа может идти это значение) 
        
    return chain

def generate_text(filename, length, n_gram=2): # Функция генерации текста
    chain = build_markov_chain(filename, n_gram) 
    if not chain: # Если после вызова функции вернулся None
        return "Не удалось построить цепь (файл пуст, не найден или текст слишком короткий)."

    # Выбираем стартовое слово исходя из заглавной буквы 
    valid_starts = [key for key in chain.keys() if key[0][0].isupper()] # Генератор списка стартовых слов из ключей, где key[0][0] выбирает первое слово и первую букву этого слова и .isupper() проверяет ее на заглавность
    
    if not valid_starts:
        # Если слов с заглавными нет, берем любое случайное
        current_key = random.choice(list(chain.keys())) # random.choice работает только с последовательностями с индексацией, поэтому добавляем list 
    else:
        current_key = random.choice(valid_starts)

    # Создаем список, куда передаются сгенерированные слова 
    generated_words = list(current_key)

    # Генерируем оставшиеся слова
    for j in range(length - len(current_key)): # Цикл выполняется столько, сколько осталось слов сгенерировать (заданная длина-сгенерированные слов)
        if current_key in chain: # Проверка есть ли текущей ключ в словаре
            # Выбираем случайное следующее слово из возможных
            next_word = random.choice(chain[current_key])
            generated_words.append(next_word) # .append добавляет слово в итоговый текст
            
            # Обновляем ключ для следующего шага и берем последние (n_gram - 1) слов (например для n_gram=2 -1 значит берет только что добавленное слово, для n_gram=3 -2 берет два последних слова и т.д.) 
            current_key = tuple(generated_words[-(n_gram - 1):])
        else:
            # Если для текущего ключа нет продолжения в словаре (слово встретилось в конце текста всего один раз)
            break

    return " ".join(generated_words) # .join склеивает элементы списка, вставляя между ними пробел " "


if __name__ == "__main__":
# Задаем имя файла и длину результата
 input_file = "filename.txt" 
 output_length = 100
     
 print(" Генерация с памятью в 2 слова (пары) ")
 text_2 = generate_text(input_file, output_length, n_gram=2)
 print(text_2)
 
 print("\n Генерация с памятью в 3 слова (тройки) ")
 text_3 = generate_text(input_file, output_length, n_gram=3)
 print(text_3)
