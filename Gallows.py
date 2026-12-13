import random

# Список слов (существительные, не менее 3 букв)
wordList = ('horse', 'wave', 'window', 'human', 'cat', 'dog', 'elephant', 
            'яблоко', 'дом', 'кот', 'собака', 'машина', 'книга', 'солнце')

max_lives = 10
life = max_lives

# Выбираем слово минимум из 3 букв
nowWord = random.choice(wordList)
while len(nowWord) < 3:
    nowWord = random.choice(wordList)

textnow = list(nowWord)
fakeWord = ['*'] * len(nowWord)
game = True
useLetter = []

def draw_gallows(wrong_guesses):
    """Рисует виселицу в зависимости от количества неправильных попыток"""
    print()
    if wrong_guesses == 0:
        print("  +---+")
        print("  |   |")
        print("      |")
        print("      |")
        print("      |")
        print("      |")
        print("=======")
    elif wrong_guesses == 1:
        print("  +---+")
        print("  |   |")
        print("  O   |")
        print("      |")
        print("      |")
        print("      |")
        print("=======")
    elif wrong_guesses == 2:
        print("  +---+")
        print("  |   |")
        print("  O   |")
        print("  |   |")
        print("      |")
        print("      |")
        print("=======")
    elif wrong_guesses == 3:
        print("  +---+")
        print("  |   |")
        print("  O   |")
        print(" /|   |")
        print("      |")
        print("      |")
        print("=======")
    elif wrong_guesses == 4:
        print("  +---+")
        print("  |   |")
        print("  O   |")
        print(" /|\\  |")
        print("      |")
        print("      |")
        print("=======")
    elif wrong_guesses == 5:
        print("  +---+")
        print("  |   |")
        print("  O   |")
        print(" /|\\  |")
        print(" /    |")
        print("      |")
        print("=======")
    elif wrong_guesses == 6:
        print("  +---+")
        print("  |   |")
        print("  O   |")
        print(" /|\\  |")
        print(" / \\  |")
        print("      |")
        print("=======")
    else:
        # Полная виселица для 7-10 ошибок
        print("  +---+")
        print("  |   |")
        print("  X   |")
        print(" /|\\  |")
        print(" / \\  |")
        print("      |")
        print("=======")

def checkWord(life, game, textnow, fakeWord, useLetter, wrong_guesses):
    if life > 0:
        if game == True:
            find = 0
            print('\nВведите букву:')
            text = input().lower()
            
            # Проверка на одну букву
            if len(text) != 1 or not text.isalpha():
                print('Пожалуйста, введите одну букву!')
                checkWord(life, game, textnow, fakeWord, useLetter, wrong_guesses)
                return
            
            if text not in useLetter:
                useLetter.append(text)
                for i in textnow:
                    if text == i:
                        find += 1
                if find > 0:
                    print('Да! Такая буква есть!')
                    x = 0
                    for i in textnow:
                        if i == text:
                            fakeWord[x] = text
                        x += 1
                    # Проверка на победу
                    if '*' not in fakeWord:
                        game = False
                        print('\n' + ''.join(fakeWord))
                        print('\nПоздравляю! Вы выиграли!')
                        print('Загаданное слово:', ''.join(textnow))
                        return
                else:
                    wrong_guesses += 1
                    life -= 1
                    print('Нет такой буквы! -1 жизнь')
                    print(f'Осталось жизней: {life}')
                    draw_gallows(wrong_guesses)
                
                print('\nТекущее слово:', ''.join(fakeWord))
                print('Использованные буквы:', ', '.join(useLetter))
                
                if life > 0 and game:
                    checkWord(life, game, textnow, fakeWord, useLetter, wrong_guesses)
            else:
                print('Эту букву уже называли!')
                checkWord(life, game, textnow, fakeWord, useLetter, wrong_guesses)
        else:
            print('\nИгра окончена. Вы победили!')
    else:
        print('\nИгра окончена - жизни закончились!')
        print('Загаданное слово:', ''.join(textnow))

print('=' * 30)
print('ИГРА "ВИСЕЛИЦА"')
print('=' * 30)
print(f'Ваше слово ({len(nowWord)} букв):')
print(''.join(fakeWord))
draw_gallows(0)

checkWord(life, game, textnow, fakeWord, useLetter, 0)
