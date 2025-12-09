print('hello'*100)
print('hello')
print('hello')
print('hello')
 
# циклы: for-для and while-пока 

# цикл for нужен чтобы повторять действие  несколко раз, (список, строка,
# диапазон чисел, кортежи и т.д. )
# for переменная in последовательность:
    #    дейсвие 

# range(start,stop, step) -  генератор чисел, он создает последовательность
# чисел по который проходит цикл
for name in range(1, 11):
    print(name,'hello')

names = ['jiraf', 'Aibek', 'begemot', 'Gena', 'begemot', 'Gena', 'Mars',]
for name in names:
    print('Привет', name)
    # Циклы 
    # for | while 

    # цикл - это когда программа повторяет одно и то же действие много раз

    # цикл for перебирает элементы какого-то набора (списка, строки, диапазоны чисел и т.д.)

    # range() "генератор чисел". он создает последовательость чисел которые удобно перебирать в цикле 
    # range(start, stop, step)

    # for переменная in последовательность:
    #    дейсвие
    for num in range(0, 101,2):
        print(num,'hello') 

        numbers = []
        for num in range(1,101,2):
            numbers.append(num)
        print(numbers)

        name = 'Abdul345bosid35'
        nums = []
        for n in name:
            if n. isdigit():
                nums.append(n)
        print(nums)

        lista = ['Gena', 'Aibek', 'Mili']
        lst = []
        for l in lista:
            lst.apped(l.upper())
        print(lst)

        # float неизменяемый тип 
        # str 
        # int неизменяемый тип 
        # bool неизменяемый тип
        # list [] изменяемый тип данных
        # tuple () неизменяемый тип данных 
        # set - множества - {34,46,557}
        # dict - dictionary - словари {key:value}
        names = {
            'Elnura':17,
            'Davlet':18,
            'Gena':34,
        }
        for n, v in names.items():
            print(n, v+1)

            # у нас есть список телефонных номеров, нам надо создать программу которая будет спрашивать дейсвие:
            # 1-добавить новый номер телефона 
            # 2-удалить номер телефона
            # 3-поиск имени и вывод имени и телефона 
            # 4-изменение имени ителефона 
            # так же должна быть проверка на длину имени, имя должен быть выше двух символов
            # номер телефона должен бфть равно из 9 символов, не больше и не меньше, 
            # программа должна проверять это и если не соотвествует длине, то говорить пользователю о том что надо исправить
            contact_names = {
                'Davlet': 770700700,
                'Aliya': 202456456,
                'Adilet': 550343434,
            }

num_request = input("1-добавить новый номер телефона\n2-удалить номер телефона\n3-поиск имени и вывод имени ителефона\n4-изменение имени и телефона\nВыберите дейсвие")
if num_request == '1':
    new_name = input("Введите имя: ").title()
    if len(new_name) >2 and len(new_name)< 20:
        new_numbers = input("Введите номер телефона: ")
        if len(new_name) == 9:
            contact_names[new_name] = new_numbers
            print(contact_names)
        else:
            print("номер должен быть 9 символов")
    else:
        print("имя должен быть от 3х и выше символов")
elif num_request == '2':
    for i, v in contact_names.items():
        print('Имя:', i,"Номер:",v)
        del_name = input("Введите для удаления:").title()
        if del_name in contact_names.keys():
            print(contact_names[del_name], 'успешно удален')
            del contact_names[del_name]
            print(contact_names)
    else:
        print(del_name, 'не найден')
elif num_request =='3':
    search_name = input("Введите имя для поиска:").title
    if search_name in contact_names.keys():
        print(search_name, contact_names[search_name])
    else:
        print("нет такого контакта")
elif num_request == '4':
    choice = input("1-изменить имя\n2-изменить номер\nДейсвие:")
    if choice == '1':
        print(contact_names)
        old_name = input("Введите прошлое имя: ")
        if old_name in contact_names.keys():
            new_name = input("Введите новое имя:")
            contact_names[new_name]=contact_names.pop(old_name)
            print("Контакт успешно изиенен")
            print(contact_names)
    elif choice == '2':
        name = input('Введите имя контакта:').title()
        if name  in contact_names.keys():
            new_phone = input('Введите номер')
            if len(new_phone) == 9:
                contact_names[name]= new_phone
                print("Успешно изменено")
                print(contact_names)
            else:
                print("длина номера от 9 символов")
        else:
            print("Нет такого контакта")

menu_food = {
    "Плов": 250,
    "Манты": 300,
    "Лагман": 280,
    "Шашлык": 400,
    "Бешбармак": 500
}
menu_drinks = {
    "Чай": 50,
    "Кофе": 120,
    "Кумыс": 150,
    "Айран": 80,
    "Сок": 100
}
# cart = [] Ваша корзина куда кладается стоимость заказов   
while True:
 req = int(input('1. Показать меню блюд\n2. Показать меню напитоков\n3. Заказать блюдо\n4.Заказать напиток\n5. Показать корзину и итоговую сумму\n6. Выйти\nВыберите действие:'))
if req == 1:
    for k, v in menu_food.items():
        print(f"{k}: {v}сом")
elif req == 3:
    print(menu_food)
    name_food = input("какое блюдо хотите?").title()
    if name_food in menu_food:
        cart.append(menu_food[name_food])
        print(cart)
elif req == 4:
    print(menu_drinks)
    name_drink = input("какой напиток хотите")
    
