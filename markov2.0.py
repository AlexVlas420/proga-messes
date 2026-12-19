import random
import argparse
import sys


def read_and_clean_text(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Ошибка: Файл '{filename}' не найден.")
        sys.exit(1)
    except UnicodeDecodeError:
        
        try:
            with open(filename, 'r', encoding='cp1251') as file:
                return file.read()
        except UnicodeDecodeError:
            print(f"Ошибка: Не удалось прочитать файл '{filename}'. Неподдерживаемая кодировка (нужен UTF-8 или CP1251).")
            sys.exit(1)


def build_markov_chain(text, n_gram=2):

    words = text.split()
    
    if len(words) < n_gram:
        return None

    chain = {}
    for i in range(len(words) - n_gram + 1):
        key = tuple(words[i : i + n_gram - 1])
        next_word = words[i + n_gram - 1]
        
        if key not in chain:
            chain[key] = []
        chain[key].append(next_word)
        
    return chain


def generate_text(chain, length, n_gram=2):
    
    if not chain:
        return "Не удалось сгенерировать текст: исходный текст слишком короткий."

    
    valid_starts = [key for key in chain.keys() if key[0][0].isupper()]
    
    if not valid_starts:
        
        current_key = random.choice(list(chain.keys()))
    else:
        current_key = random.choice(valid_starts)

    generated_words = list(current_key)

    for _ in range(length - len(current_key)):
        if current_key in chain:
            next_word = random.choice(chain[current_key])
            generated_words.append(next_word)
            
            current_key = tuple(generated_words[-(n_gram - 1):])
        else:
            break

    return " ".join(generated_words)


def main():
    parser = argparse.ArgumentParser(description="Генератор текста на цепях Маркова.")
    parser.add_argument("filename", help="Имя исходного текстового файла")
    parser.add_argument("length", type=int, help="Желаемая длина текста в словах")
    
    args = parser.parse_args()

    
    text = read_and_clean_text(args.filename)

    
    chain_2 = build_markov_chain(text, n_gram=2)
    chain_3 = build_markov_chain(text, n_gram=3)

    
    print("--- Генерация с памятью в 2 слова (пары) ---")
    print(generate_text(chain_2, args.length, n_gram=2))

    print("\n--- Генерация с памятью в 3 слова (тройки) ---")
    print(generate_text(chain_3, args.length, n_gram=3))


if __name__ == "__main__":
    main()
