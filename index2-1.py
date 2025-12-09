name = 'Abdulatif'
prof = 'student'
age = 18
# конкатенация строк (сложение строк ) с помощью + 
bio = 'I am '+name+','+str(age)+'years, I am a '+prof
print(bio)
# форматирование строк с помощью f-строк
bio2 = f'I am {name}, {age} years, I am a {prof}'
print(bio2)
# форматирование строк с поимощью метода format
bio3 = 'I am {0}, {1} years, I am a {2}'. format(name, age, prof)
print(bio3)

# индексы это порядковый номер символа в строке
# индексы начинаются с 0
name = 'Abdulatif Mirzaumarov Azizbekovich'
print(name[7],name[8],name[9],name[10],)

# срезы строк (substring) [start:stop:step]
print(name[0:6]) # с 0 индекса по 6 не включая 
print(name[7:17]) #
print(name[0:14:2]) # шаг 2
print(name[:6]) # с начала по 6 не включая 
print(name[::-1]) # реверс стороки





name = 'Алиса, Бека, Гена, Арслан, Арген, Артем'
#012345678
print(name[7], name[8], name[9], name[10])
print(name[7:11]) # срезы [start:stop:step]
print(type(name))
name = name.upper() # преобразует в верхних регистр
print(name)
print(name.find("ГЕНА"))
print(name.replace("А", "О"))

# int - целые числа 1, 10, -3535
# float - число с остатком 111.435, -4546.43
# str - строки "", '', """"""
# bool - True==1 False==0
# LIST - списки - изменяемый тип данных, который может хранить разные типыданных в себе
na = [354, 435.56,'Aibek', True, ['hello'],45]
print(type(na))
print(na[2])
print(na[2][0:3])
na.append('Elnura') # добовляет обьект в конец сиписка
na.insert(3, 'Gena') # добовляет обьект в тот индекс который указан
na.remove(True) # удаляет по обьекту 
na.pop(1) # удаляет по индексу
print(na)


# Задача: телефонная книжка, у нас список имен, мы должны заполнить его именами наших контактов, то есть у нас должна быть функция для добовление имени контакта и поиска контактов по имени  # добавить третье условие, на удаление, когда челоек выбирает цифру 3, он удалял выбранное или указанное имя
contact_names = ['Abdulatif', 'Yusuf', 'Zahid', 'Botirali', 'Abdullo']
print(" Dfib rjynfrns:", contact_names)
request = int(input("Нажмите на 1 - если хотите долбавить новое имя \nНажмите на 2 - если хотите искать имя \nВаш выбор:"))
if request == 1:
    new_name = input('Введите для добовления :').title()
    contact_names.append(new_name)
    print(contact_names)
elif request == 2:
    name = input('Введите имя для поиска: ').title()
    if name in contact_names:
        print(name)
    else:
        print("нет такого имени") 
elif request == 3:
    name = input('Введите имя для удаления: ').title()
    if name in contact_names:
        contact_names.remove(name)   
    print(contact_names) 
else:
    print("нет токого имени")


# Задача: список сиписок любимых фильмов 
# У нас есть список фильмов. Студент может добавить фильм, найти фильм в списке или удалить фильм, и наконец изменить фильм.
    movies = ["Люси", "Аватар", "Титаник", "Матрица" "Гладиатор"]
    req = int(input('1-доб, 2-удалить, 3-поиск, 4-поиск'))



# Задача: список заказов в ресторане
# У нас есть список блюд, и студент может:
# 1 добавить новое блюдо в заказ,
# 2 проверить, есть ли блюдо в заказе,
# 3 удалить блюдо из заказа.
# 4 изменить блюдо из заказа.
orders = ["Пицца", "Бургер", "Суши", "Салат", "Паста"]
