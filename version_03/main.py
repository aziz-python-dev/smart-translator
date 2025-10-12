from pathlib import Path
import json, sys

def main(): 
    print('Это программа переводит слова с русского на английский'
          '\nи с английского на русский\n')
    
    string = 'да'
    while string.lower() == 'да':
        sentence = input("Какое слово желаете перевести: ")
        
        if sentence.lower() == 'да':
            continue
        elif sentence.lower() == 'нет':
            break
        
        if ('с английского на русский' in sentence) or ('на русский' in sentence) or ('на русском' in sentence):
            status = True
        elif ('с русского на английский' in sentence) or ('на английский'in sentence) or ('на английском' in sentence):
            status = False
        else:
            print('Пожалуста введите правильное предложение.')
            continue
        
        keywords, unknownwords = def_words(sentence, status)
        
        key_val = check_words(keywords, status)
        
        show_info(key_val, status)
        
        learn_def(unknownwords,status)        
        
        string = input('\nЖелаете ли продолжить? (да/нет) ')

def def_words(sentence, status): 
    """Определить слова которые нужно перевести."""                 
    parts = [el.replace(',', '').lower() if ',' in el else el.lower() for el in sentence.split()]
    try:
        parts = [el for el in parts if el not in cr_list()]      
        
        if status:       
            keywords = [k for k in parts if k in cr_dict1().keys()] 
            unknownwords = [n for n in parts if n not in cr_dict1().keys()]
        else:
            keywords = [k for k in parts if k in cr_dict2().keys()] 
            unknownwords = [n for n in parts if n not in cr_dict2().keys()]  
    except FileNotFoundError:
        sys.exit("Файл не обнаружен. Проверьте наличие файлов в папке.")
    except UnboundLocalError:
        sys.exit("Обнаружена несвязанная локальная ошибка!")
    except:
        sys.exit("Обнаружена неизвестная ошибка!")   
        
    return keywords, unknownwords      
    
def cr_dict1():
    """Функция cr_dict создает словарь для анг-русс."""
    path = Path('trRU.json')
    contents = path.read_text()
    dict_words = json.loads(contents)

    return dict_words

def cr_dict2():
    """Функция cr_dict создает словарь для русс-англ."""
    path = Path('trEng.json')
    contents = path.read_text()
    dict_words = json.loads(contents)

    return dict_words

def cr_list():
    """Функция cr_list создает список для слов конструкторов."""
    path = Path('fillers.json')
    contents = path.read_text()
    fillers = json.loads(contents)

    return fillers

def check_words(keywords, status):
    """
    Функция check_keywords возвращает список 
    значений исходя из ключевых слов.
    """
    if status:         
        key_val = {k:cr_dict1().get(k) for k in keywords if k in cr_dict1()}
    else:        
        key_val = {k:cr_dict2().get(k) for k in keywords if k in cr_dict2()}       
            
    return key_val           

def show_info(key_val, status):
    """Показывает информацию пользователю."""
    if status:
        for key,val in key_val.items():
            print(f"\tСлово {key} с английского на русский будет {val}")
    else:
        for key,val in key_val.items():
            print(f"\tСлово {key} с русского на английский будет {val}")
    
def learn_def(unknownwords, status): 
    """Функция learn_def просит у пользователя 
    дать определения неопознанным словам.
    """
    if status:
        path = Path('trRU.json')
        contents = path.read_text()
        dict_ks = json.loads(contents)
    else:
        path = Path('trEng.json')
        contents = path.read_text()
        dict_ks = json.loads(contents)    
    
    for key in unknownwords:
        print(f"К сожалению я незнаю как переводится слово {key.lower()}")
        answer = input(f'Хотите рассказать мне как переводится {key.lower()}? (да/нет) ')
        if answer.lower() == 'да':
            print(f'Тогда дайте перевод этому слову {key.lower()}')
            dict_ks[key] = input(f'Перевод слову {key.lower()}: ')
            print('Спасибо что поделились со мной информацией я ее обязательно не забуду!')
        else:
            print('Чтож, если захотите поделиться переводом обязательно сообщите')

    if status:
        path_1 = Path('trRU.json')
        contents = json.dumps(dict_ks)
        path_1.write_text(contents)
    else:
        path_1 = Path('trEng.json')
        contents = json.dumps(dict_ks)
        path_1.write_text(contents)

if __name__ == '__main__':
    main()