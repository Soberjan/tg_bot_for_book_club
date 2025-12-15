import random
import os

file_name = '/home/niger/tg_bot/mime.txt'
max_file_size = 100000 # В байтах

def add_phrase(phrase):
    phrase = phrase + '\n'

    f = open(file_name, 'r+')

    if os.path.getsize(file_name) > max_file_size:
        return 'Попроси Саню расширить хранилище слов или удалить ненужные фразочки, я переполнен'
    
    lines = f.readlines()
    for i in range(len(lines)):
        if phrase.lower() == lines[i].lower():
            return 'Я уже знаю эту фразочку :)'

    f.write(phrase)
    f.close()
    return 'Запомнил!'

def cite():
    f = open(file_name, 'r')
    lines = f.readlines()
    f.close()

    n = len(lines)
    if n == 0:
        return
    
    line_num = random.randint(0, n-1)
    return lines[line_num]

if __name__ == '__main__':
    # print(add_phrase('В начале было слово'))
    # add_phrase('В начале было слово')
    # add_phrase('Все слова - пиздеж')
    # print(cite())
    # print(random.randint(0, 100))
    s = '!Запомни слово'
    a, b = s.split(' ', 1)
    print(a)
    print(b)