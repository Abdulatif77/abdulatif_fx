# Напишите функцию order(menu), которая:
# 1. Спрашивает у полльзователя, что он хочет закзать (несколько раз, пока не введёт стоп). 
# 2. Если блюда нет в меню - выводит сообщение "Такого блюда нет"
# 3. Если есть



def order(menu):
    total = 0 # итог сумма
    ordered = [] # список закзанных бдюл
    while True:
        item = input("Что закажете? ")
        if item == 'стоп':
            break
        if item in menu:
            # total = total + menu[item]
            total += menu[item]
            ordered.append(item)
            print(ordered)
        else:
            print('Такого блюда нет')
    print(f"Ваш заказ: {ordered}")
    print(f"Сумма: {total}")

menuList = {
    "бургер": 150,
    "пицца": 500,
    "салат": 200,
    "суп": 120,
    "чай": 50,
}
# order(menuList)

def library_system(library):
    books_taken = []
    while True:
        book = input("Какую книгу возьмёте? ")
        if book == 'стоп':
            break
        if book in library:
            library[book] -= 1
            books_taken.append(book)
            print("Взяли", book)
        elif library[book] == 0:
            print('Эта книга закончилась')
        else:
            print("Такой  книги нет")
    print("Вашит книги", books_taken)

library = {
    "Гарри Поттер": 3,
    "Властелин колец": 2,
    "Три мушкетёра": 2
}


